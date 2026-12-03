# -*- coding: utf-8 -*-
#
# Copyright (C) 2016-2026 arneson
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

from __future__ import absolute_import, division, print_function, unicode_literals

import requests
import base64
import binascii
import time
import re
import struct
import threading
from concurrent.futures import ThreadPoolExecutor
from collections import OrderedDict
import math
import xml.etree.ElementTree as ET

try:
    # Python 3
    from urllib.parse import urljoin
except:
    # Python 2.7
    from urlparse import urljoin
    from urllib import unquote_plus

from .debug import log


HEAD_PROBE = 4096          # so viele Bytes je Segment werden zur Analyse geladen
CHUNK = 64 * 1024

_session = requests.Session()
_session.mount('https://', requests.adapters.HTTPAdapter(pool_maxsize=16))


#------------------------------------------------------------------------------
# A thread-safe object cache
#------------------------------------------------------------------------------

class ThreadSafeCache:

    def __init__(self, size=20):
        self.d, self.size, self.lock = OrderedDict(), size, threading.Lock()
        self.building = {}

    def get(self, key, factory):
        with self.lock:
            if key in self.d:
                self.d.move_to_end(key)
                return self.d[key]
            ev = self.building.get(key)
            if ev is None:
                ev = self.building[key] = threading.Event()
                owner = True
            else:
                owner = False
        if not owner: # parallel request for the same object
            ev.wait(60)
            with self.lock:
                if key in self.d:
                    return self.d[key]
            raise IOError('Object not in cache')
        try:
            value = factory()
            with self.lock:
                self.d[key] = value
                while len(self.d) > self.size:
                    self.d.popitem(last=False)
            return value
        finally:
            with self.lock:
                self.building.pop(key, None)
            ev.set()


#------------------------------------------------------------------------------
# Local MPD-to-HLS converter
#------------------------------------------------------------------------------

class MPD2HLS:
    """Convert an MPD (SegmentTemplates with/without SegmentTimeline) to HLS."""

    NS = {'d': 'urn:mpeg:dash:schema:mpd:2011'}

    def __init__(self, mpd, base_url=''):
        """
        :param mpd:      MPD as XML-String, Bytes or Base64-String
        :param base_url: optional, Base for relative Segment-URLs
        """
        self.base_url = base_url
        self.xml = self._decode(mpd)

    def to_m3u8(self):
        """Returns the HLS Playlist as String"""
        init_url, timescale, segments = self._parse()
        if not segments:
            raise ValueError('MPD has no segments')

        max_ticks = max(d for _, d in segments)
        target = max(1, -(-max_ticks // timescale))

        lines = [
            '#EXTM3U',
            '#EXT-X-VERSION:6',
            '#EXT-X-PLAYLIST-TYPE:VOD',
            '#EXT-X-INDEPENDENT-SEGMENTS',
            '#EXT-X-TARGETDURATION:%d' % target,
            '#EXT-X-MEDIA-SEQUENCE:0',
        ]
        if init_url:
            lines.append('#EXT-X-MAP:URI="%s"' % init_url.replace('"', '%22'))
        for url, ticks in segments:
            lines.append('#EXTINF:%.5f,' % (ticks / timescale))
            lines.append(url)
        lines.append('#EXT-X-ENDLIST')
        return '\n'.join(lines) + '\n'

    @staticmethod
    def _decode(mpd):
        if isinstance(mpd, bytes):
            mpd = mpd.decode('utf-8', 'replace')
        text = mpd.strip()
        if text.startswith('<'):
            return text
        try:
            raw = base64.b64decode(text + '=' * (-len(text) % 4))
            decoded = raw.decode('utf-8').strip()
        except (binascii.Error, ValueError, UnicodeDecodeError):
            raise ValueError('MPD is no Base64 string')
        if not decoded.startswith('<'):
            raise ValueError('Base64 string is no XML')
        return decoded

    @staticmethod
    def _duration(s):
        """ISO-8601 Duration 'PT3M17.089S' → Seconds."""
        m = re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:([\d.]+)S)?', s or '')
        if not m:
            return 0.0
        d, h, mi, sec = (float(x) if x else 0.0 for x in m.groups())
        return d * 86400 + h * 3600 + mi * 60 + sec

    @staticmethod
    def _fill(tpl, rep_id, bw, number=None, time=None):
        tpl = tpl.replace('$RepresentationID$', rep_id).replace('$Bandwidth$', bw)
        for name, val in (('Number', number), ('Time', time)):
            if val is None:
                continue
            tpl = re.sub(r'\$%s%%0?(\d+)d\$' % name,
                         lambda m: str(val).zfill(int(m.group(1))), tpl)
            tpl = tpl.replace('$%s$' % name, str(val))
        return tpl.replace('$$', '$')

    def _url(self, u):
        return urljoin(self.base_url, u) if self.base_url else u

    def _parse(self):
        ns = self.NS
        root = ET.fromstring(self.xml)
        aset = root.find('.//d:AdaptationSet', ns)
        if aset is None:
            raise ValueError('No AdaptationSet found')
        reps = aset.findall('d:Representation', ns)
        if not reps:
            raise ValueError('No Representation found')
        # Choose max Bandwidth
        rep = max(reps, key=lambda r: int(r.get('bandwidth', 0)))
        rep_id, bw = rep.get('id', ''), rep.get('bandwidth', '0')

        st = rep.find('d:SegmentTemplate', ns)
        if st is None:
            st = aset.find('d:SegmentTemplate', ns)
        if st is None:
            raise ValueError('No SegmentTemplate found')

        timescale = int(st.get('timescale', 1))
        number = int(st.get('startNumber', 1))
        media = st.get('media', '')
        init = st.get('initialization')
        init_url = self._url(self._fill(init, rep_id, bw)) if init else None

        segments = []
        tl = st.find('d:SegmentTimeline', ns)
        if tl is not None:
            t = 0
            for s in tl.findall('d:S', ns):
                t = int(s.get('t', t))
                d = int(s.get('d'))
                for _ in range(int(s.get('r', 0)) + 1):
                    segments.append((self._url(self._fill(media, rep_id, bw, number, t)), d))
                    t += d
                    number += 1
        else:
            d = int(st.get('duration', 0))
            if not d:
                raise ValueError('SegmentTemplate without duration and SegmentTimeline')
            total = int(round(self._duration(root.get('mediaPresentationDuration')) * timescale))
            count = max(1, math.ceil(total / d))
            for i in range(count):
                ticks = d if i < count - 1 else (total - d * (count - 1)) or d
                segments.append((self._url(self._fill(media, rep_id, bw, number + i, i * d)), ticks))
        return init_url, timescale, segments


#------------------------------------------------------------------------------
# Helper function to handle MP4
#------------------------------------------------------------------------------

def _boxes(b, off=0, end=None):
    """Iterate over MP4 boxes: (typ, offset, header_len, size)."""
    end = len(b) if end is None else end
    while off + 8 <= end:
        size, typ = struct.unpack('>I4s', b[off:off + 8])
        hdr = 8
        if size == 1:
            if off + 16 > end:
                return
            size = struct.unpack('>Q', b[off + 8:off + 16])[0]
            hdr = 16
        elif size == 0:
            size = end - off
        if size < hdr:
            return
        yield typ.decode('latin1'), off, hdr, size
        off += size


def _patch_init(init, seconds):
    """Put total duration in mvhd/tkhd/mdhd/mehd and get the Track-ID."""
    b = bytearray(init)
    state = {'mvts': 1000, 'track_id': 1}

    def put(pos, version, ts):
        d = int(round(seconds * ts))
        if version == 1:
            b[pos:pos + 8] = struct.pack('>Q', d)
        else:
            b[pos:pos + 4] = struct.pack('>I', min(d, 0xFFFFFFFF))

    def walk(off, end):
        for t, o, h, s in _boxes(b, off, end):
            if t in ('moov', 'trak', 'mdia', 'mvex'):
                walk(o + h, o + s)
                continue
            if t not in ('mvhd', 'tkhd', 'mdhd', 'mehd'):
                continue
            v, p = b[o + h], o + h + 4
            if t == 'mehd':
                put(p, v, state['mvts'])
            elif t == 'tkhd':
                tid_pos = p + (16 if v == 1 else 8)
                state['track_id'] = struct.unpack('>I', b[tid_pos:tid_pos + 4])[0]
                put(tid_pos + 8, v, state['mvts'])
            else:  # mvhd / mdhd: creation, modification, timescale, duration
                ts_pos = p + (16 if v == 1 else 8)
                ts = struct.unpack('>I', b[ts_pos:ts_pos + 4])[0] or 1
                if t == 'mvhd':
                    state['mvts'] = ts
                put(ts_pos + 4, v, ts)

    walk(0, len(b))
    return bytes(b), state['track_id']


def _sidx(track_id, timescale, refs):
    """sidx-Box (Version 1); refs = [(bytes, duration_in_ticks), ...]."""
    body = struct.pack('>BxxxIIQQHH', 1, track_id, timescale, 0, 0, 0, len(refs))
    for size, dur in refs:
        body += struct.pack('>III', size & 0x7FFFFFFF, dur, 0x90000000)
    return struct.pack('>I4s', 8 + len(body), b'sidx') + body


def _moof_offset(head):
    """Offset of the first moof-Box (first styp/sidx/prft are skipped)."""
    for t, o, _, _ in _boxes(head):
        if t == 'moof':
            return o
    return None

#------------------------------------------------------------------------------
# Virtual seekable track for an MPD Dash stream
#------------------------------------------------------------------------------

class SeekableTrack:

    def __init__(self, mpd, debugLog=False, logFiles=False):
        startTime = time.monotonic()
        self.http = _session
        self.debug = debugLog
        if self.debug and logFiles:
            log.info('[HTTP] MPD-Data: %s' % mpd.decode('utf-8', 'replace'))
        init_url, self.timescale, segs = MPD2HLS(mpd)._parse()
        if not init_url:
            raise ValueError('MPD without initial segment')
        duration = sum(d for _, d in segs) / float(self.timescale)

        with ThreadPoolExecutor(max_workers=16) as pool:
            f_init = pool.submit(self._get, init_url)
            probes = list(pool.map(self._probe, [u for u, _ in segs]))
        init, track_id = _patch_init(f_init.result(), duration)

        # parts: (virtual_start, length, url, skip_in_segment)
        self.segments = []
        refs = []
        for (url, ticks), (skip, size) in zip(segs, probes):
            self.segments.append([0, size - skip, url, skip])
            refs.append((size - skip, ticks))
        self.header = init + _sidx(track_id, self.timescale, refs)
        pos = len(self.header)
        for s in self.segments:
            s[0] = pos
            pos += s[1]
        self.size = pos
        self.duration = duration
        startTime = int(1000*(time.monotonic() - startTime))
        if self.debug:
            log.info('[HTTP] Analyzed MPD in %dms. Stream has %d segments and is %ds long' % (startTime, len(self.segments), duration))

    def _get(self, url):
        r = self.http.get(url, timeout=20)
        r.raise_for_status()
        return r.content

    def _probe(self, url):
        """Returns (skip, total_size) from a segment with a small Range-Request."""
        r = self.http.get(url, headers={'Range': 'bytes=0-%d' % (HEAD_PROBE - 1)}, timeout=20)
        r.raise_for_status()
        if r.status_code == 206:
            m = re.search(r'/(\d+)', r.headers.get('Content-Range', ''))
            head, total = r.content, int(m.group(1)) if m else None
        else: # Server ignored range request
            head = r.content
            total = len(head)
        skip = _moof_offset(head)
        if skip is None or total is None:
            head = self._get(url)
            total, skip = len(head), _moof_offset(head) or 0
        return skip, total

    def iter_range(self, start, end):
        """Return the bytes [start, end] of the virtual file."""
        if start < len(self.header):
            yield self.header[start:min(end + 1, len(self.header))]
        for vstart, length, url, skip in self.segments:
            vend = vstart + length - 1
            if vend < start:
                continue
            if vstart > end:
                break
            a = max(start, vstart) - vstart + skip   # Byte-Bereich im Upstream-Segment
            b = min(end, vend) - vstart + skip
            for chunk in self._fetch(url, a, b):
                yield chunk

    def _fetch(self, url, a, b):
        need = b - a + 1
        if self.debug:
            log.info('[HTTP] Fetching %d-%d from %s' % (a, b, url.split('?')[0].split('/')[-1]))
        with self.http.get(url, headers={'Range': 'bytes=%d-%d' % (a, b)},
                           stream=True, timeout=20) as r:
            r.raise_for_status()
            drop = a if r.status_code == 200 else 0  # Fallback: Server ohne Range
            for chunk in r.iter_content(CHUNK):
                if drop:
                    if len(chunk) <= drop:
                        drop -= len(chunk)
                        continue
                    chunk, drop = chunk[drop:], 0
                chunk = chunk[:need]
                need -= len(chunk)
                yield chunk
                if need <= 0:
                    return
        if need > 0:
            raise IOError('Segment too short: %s' % url)

# End of File