# -*- coding: utf-8 -*-
#
# Copyright (C) 2016-2021 arneson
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

from .common import Const, addon

#------------------------------------------------------------------------------
# Global Definitions
#------------------------------------------------------------------------------

class Msg(object):
    # Settings texts
    i30001 = 30001 # Session Data
    i30002 = 30002 # Extended
    i30004 = 30004 # Music Quality
    i30005 = 30005 # Lossless (FLAC,ALAC)
    i30006 = 30006 # High (320 kBit/s)
    i30007 = 30007 # Low (96 kBit/s)
    i30008 = 30008 # User ID
    i30009 = 30009 # Client Secret
    i30010 = 30010 # Subscription Type
    i30011 = 30011 # Country for Local Media
    i30012 = 30012 # Hifi
    i30013 = 30013 # Premium
    i30014 = 30014 # Max. number of list items per page
    i30015 = 30015 # Client Unique Key
    i30016 = 30016 # Mark Favorites in Labels
    i30017 = 30017 # Append User Paylist Names to Labels
    i30018 = 30018 # Lossless Streaming Option
    i30019 = 30019 # Session-ID
    i30020 = 30020 # Device
    i30021 = 30021 # MQA (Master Audio)
    i30022 = 30022 # Access Token expires at
    i30023 = 30023 # Show Album Year in Labels
    i30024 = 30024 # Add MQA or Atmos to Labels
    i30025 = 30025 # Options
    i30026 = 30026 # Client ID
    i30027 = 30027 # Addon-Settings
    i30028 = 30028 # Device Name
    i30029 = 30029 # Enable lyrics
    i30030 = 30030 # Install TIDAL lyrics scraper
    i30031 = 30031 # Uninstall TIDAL lyrics scraper
    i30032 = 30032 # CU LRC Lyrics addon settings
    i30033 = 30033 # Install CU LRC Lyrics addon
    i30034 = 30034 # Country of the user

    # Video Settings
    i30040 = 30040 # Video Quality
    i30041 = 30041 # Max Bandwidth
    i30042 = 30042 # Video (1080p)
    i30043 = 30043 # Video (720p)
    i30044 = 30044 # Video (540p)
    i30045 = 30045 # Video (480p)
    i30046 = 30046 # Video (360p)
    i30047 = 30047 # Video (240p)
    i30048 = 30048 # Audio Only

    # Program Text
    i30101 = 30101 # Artist
    i30102 = 30102 # Album
    i30103 = 30103 # Playlist
    i30104 = 30104 # Track
    i30105 = 30105 # Video
    i30106 = 30106 # Artists
    i30107 = 30107 # Albums
    i30108 = 30108 # Playlists
    i30109 = 30109 # Tracks
    i30110 = 30110 # Videos
    i30111 = 30111 # New
    i30112 = 30112 # Local
    i30113 = 30113 # Exclusive
    i30114 = 30114 # Recommended
    i30115 = 30115 # Movies
    i30116 = 30116 # Shows
    i30117 = 30117 # Genres
    i30118 = 30118 # Moods
    i30119 = 30119 # Top 20
    i30120 = 30120 # Promotions
    i30121 = 30121 # Folder
    i30122 = 30122 # Folders
    i30123 = 30123 # Mix
    i30124 = 30124 # Mixes
    i30125 = 30125 # User Profile
    i30126 = 30126 # User Profiles

    # Main Menu
    i30201 = 30201 # My Music
    i30202 = 30202 # Home
    i30203 = 30203 # What's New
    i30206 = 30206 # Search
    i30207 = 30207 # Logout
    i30208 = 30208 # Login
    i30209 = 30209 # Please log in via a web browser with URL:
    i30210 = 30210 # Authorization problem  
    i30211 = 30211 # TIDAL Rising  
    i30212 = 30212 # Explore
    i30213 = 30213 # All my Playlists
    i30214 = 30214 # Favorite Artists
    i30215 = 30215 # Favorite Albums
    i30216 = 30216 # Favorite Playlists
    i30217 = 30217 # Favorite Tracks
    i30218 = 30218 # Favorite Videos
    i30219 = 30219 # Add to TIDAL Favorites
    i30220 = 30220 # Remove from TIDAL Favorites
    i30221 = 30221 # Show Artist
    i30222 = 30222 # Track Radio
    i30223 = 30223 # Recomended Tracks
    i30224 = 30224 # Recomended Videos
    i30225 = 30225 # Artist Bio
    i30226 = 30226 # Top Tracks
    i30227 = 30227 # Artist Radio
    i30228 = 30228 # Playlists from Artist
    i30229 = 30229 # Similar Artists
    i30230 = 30230 # Summary
    i30231 = 30231 # Added {what}
    i30232 = 30232 # Removed {what}
    i30233 = 30233 # Name of the Playlist
    i30234 = 30234 # Description (optional)
    i30235 = 30235 # Delete {what}
    i30236 = 30236 # Playlist "{name}" contains {count} items. Are you sure to delete this playlist ?
    i30237 = 30237 # Create new {what}
    i30238 = 30238 # Choose {what}
    i30239 = 30239 # Add to {what}
    i30240 = 30240 # Remove from {what}
    i30241 = 30241 # Are you sure to remove item number {entry} from this playlist ?
    i30242 = 30242 # Stream locked
    i30243 = 30243 # Tracks:{tracks} / Videos:{videos}
    i30244 = 30244 # Next Page ({pos1}-{pos2})
    i30245 = 30245 # Show Album
    i30246 = 30246 # Are you sure to remove the item from this playlist ?
    i30247 = 30247 # Remove from '{name}'
    i30248 = 30248 # Move to {what}
    i30249 = 30249 # Set as Default for {what}
    i30250 = 30250 # Reset default for {what}
    i30251 = 30251 # Rename {}
    i30252 = 30252 # Open Playlist (Audio only)"
    i30253 = 30253 # Login failed !!
    i30254 = 30254 # Open as Track/Video Playlist
    i30255 = 30255 # Open as Album Playlist
    i30256 = 30256 # Do you really want to logout ?
    i30257 = 30257 # Please set Client-ID and Client-Secret in the addon settings ! Or login with URL: {url}
    i30258 = 30258 # Clear {what}
    i30259 = 30259 # Playlist "{name}" contains {count} items. Are you sure to remove all items from this playlist ?
    i30260 = 30260 # No auto search
    i30261 = 30261 # Lock "Search for New Music"
    i30262 = 30262 # Enable "Search for New Music"
    i30263 = 30263 # Adding to {what} ...
    i30264 = 30264 # Removing from {what} ...
    i30265 = 30265 # Moving to {what} ...
    i30266 = 30266 # Edit {what}
    i30267 = 30267 # EPs and Singles
    i30268 = 30268 # Release Date: {:%m/%d/%Y}
    i30269 = 30269 # API Call Failed
    i30270 = 30270 # Other Albums and Compilations
    i30271 = 30271 # Show Session-Info
    i30272 = 30272 # Refresh Access-Token
    i30273 = 30273 # My Folders and Playlists
    i30274 = 30274 # Default {what}
    i30275 = 30275 # Favorite Mixes
    i30276 = 30276 # The folder '{folder}' contains {count} playlists.\nUser playlists will be deleted !
    i30277 = 30277 # Do you really want to delete the folder '{folder}' ?
    i30278 = 30278 # Remove '{name}' from {what}
    i30279 = 30279 # {what} is DRM protected
    i30280 = 30280 # TIDAL2 - OAuth2 Login
    i30281 = 30281 # Login-Status
    i30282 = 30282 # Not logged in. Please login via web browser !
    i30283 = 30283 # Select TIDAL APK file
    i30284 = 30284 # Failed to load APK file
    i30285 = 30285 # APK file is not a TIDAL app
    i30286 = 30286 # No Clients found in APK
    i30287 = 30287 # Attention: Device type was selected from TIDAL App
    i30288 = 30288 # Attention: No device type was selected from TIDAL App
    i30289 = 30289 # Select device type from TIDAL APK file
    i30290 = 30290 # No device type selected.\nDo you want to keep the existing device type ?
    i30291 = 30291 # E-Mail Address
    i30292 = 30292 # Show {what}
    i30293 = 30293 # Login Successful !
    i30294 = 30294 # Login Token expired (1 minute)
    i30295 = 30295 # Feed
    i30296 = 30296 # Codec {codec} not supported
    i30297 = 30297 # Step 1: Use following link to login at TIDAL 
    i30298 = 30298 # Please login here
    i30299 = 30299 # After logging in, an oops page will appear
    i30300 = 30300 # Step 2: Copy the URL into the following input field
    i30301 = 30301 # Step 3: Use the one-time authorization code to finish the login process
    i30302 = 30302 # Finish login
    i30303 = 30303 # The authorization code has been sent to the TIDAL2 addon.
    i30304 = 30304 # The login process continues in Kodi.
    i30305 = 30305 # Back to the login page
    i30306 = 30306 # Loading favorites ...
    i30307 = 30307 # Loading playlists ...
    i30308 = 30308 # Loading playlist ({item}/{max}): {name}
    i30309 = 30309 # Saving playlist cache ...
    i30310 = 30310 # Picks
    i30311 = 30311 # Public
    i30312 = 30312 # General Search
    i30313 = 30313 # I'm following
    i30314 = 30314 # Set to public
    i30315 = 30315 # Set to private
    i30316 = 30316 # Public Playlists
    i30317 = 30317 # Profile {user} follows
    i30318 = 30318 # Follow this profile
    i30319 = 30319 # Unfollow this profile
    i30320 = 30320 # Block {what}
    i30321 = 30321 # Staff Picks
    i30322 = 30322 # Clean Content
    i30323 = 30323 # My Profile
    i30324 = 30324 # Followers of {user}
    i30325 = 30325 # Add {what}
    i30326 = 30326 # Search {what}

    # Extended Settings
    i30501 = 30501 # Use Colors in Labels
    i30502 = 30502 # Enable Debug-Logging
    i30503 = 30503 # Set playback informations for Web-GUI
    i30504 = 30504 # Not a FLAC Stream !
    i30505 = 30505 # Use inputstream.ffmpegdirect as default player
    i30506 = 30506 # UI
    i30507 = 30507 # Delete Album Cache
    i30508 = 30508 # Are you sure to delete the Album Cache Database ?
    i30509 = 30509 # Add sort methods for item lists
    i30510 = 30510 # Log API JSON data
    i30511 = 30511 # Activate Fanart HTTP Server
    i30512 = 30512 # IP-Port for Fanart HTTP Server
    i30513 = 30513 # Playback Mode for AAC MPD
    i30514 = 30514 # Playback Mode for FLAC MPD
    i30515 = 30515 # inputstream.ffmpegdirect plays MPD
    i30516 = 30516 # Play as HLS
    i30517 = 30517 # Use inputstream.adaptive
    i30518 = 30518 # Use inputstream.ffmpegdirect
    i30519 = 30519 # Folder
    i30520 = 30520 # Favorites
    i30521 = 30521 # Locked Streams
    i30522 = 30522 # Own Playlists
    i30523 = 30523 # Master/MQA Audio
    i30524 = 30524 # Dolby Atmos
    i30525 = 30525 # Sony Real Audio 360
    i30526 = 30526 # Follower Profiles
    i30527 = 30527 # MPD Cache size
    i30528 = 30528 # HiRes
    i30529 = 30529 # Enable HTTP server log
    i30530 = 30530 # Use internal MPD proxy


def _T(txtid):
    if isinstance(txtid, Const.string_types):
        # Map TIDAL texts to Text IDs
        newid = {'artist': Msg.i30101, 'album': Msg.i30102, 'playlist': Msg.i30103, 'track': Msg.i30104, 'video': Msg.i30105,
                 'artists': Msg.i30101, 'albums': Msg.i30102, 'playlists': Msg.i30103, 'tracks': Msg.i30104, 'videos': Msg.i30105,
                 'featured': Msg.i30203, 'rising': Msg.i30211, 'discovery': Msg.i30212, 'movies': Msg.i30115, 'shows': Msg.i30116, 
                 'genres': Msg.i30117, 'moods': Msg.i30118, 'folder': Msg.i30121, 'folders': Msg.i30121, 'mix': Msg.i30123, 'mixes': Msg.i30123,
                 'userprofile': Msg.i30125, 'userprofiles': Msg.i30125
                 }.get(txtid.lower(), None)
        if not newid: return txtid
        txtid = newid
    try:
        txt = addon.getLocalizedString(txtid)
        return txt
    except:
        return '%s' % txtid


def _P(key, default_txt=None):
    # Plurals of some Texts
    newid = {'new': Msg.i30111, 'local': Msg.i30112, 'exclusive': Msg.i30113, 'recommended': Msg.i30114, 'top': Msg.i30119,
             'artist': Msg.i30106, 'album': Msg.i30107, 'playlist': Msg.i30108, 'track': Msg.i30109, 'video': Msg.i30110,
             'artists': Msg.i30106, 'albums': Msg.i30107, 'playlists': Msg.i30108, 'tracks': Msg.i30109, 'videos': Msg.i30110,
             'folder': Msg.i30122, 'folders': Msg.i30122, 'mix': Msg.i30124, 'mixes': Msg.i30124,
             'userprofile': Msg.i30126, 'userprofiles': Msg.i30126
             }.get(key.lower(), None)
    if newid:
        return _T(newid)
    return default_txt if default_txt else key

# End of File