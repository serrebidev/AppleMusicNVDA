# Changelog

Release history previously recorded in the README. Test results and outstanding
live checks describe each release at the time they were recorded.

## Changes in 0.4.22

- Control+M mutes only Apple Music and unmutes it at the volume you had before.
  Apple Music's own Mute button sets the volume to 0 but did not bring it back
  when pressed again in version 1.1795, so the shortcut uses the volume slider.
- 189 automated tests pass.

## Changes in 0.4.21

- Favorite, Remove favorite and Suggest Less no longer fail or leave a menu
  open when the mouse pointer happens to be over the menu. The "Add to
  Playlist" submenu opened by itself there, hid the command and stayed open.
- F6 reaches Main content at once on pages without a track list, such as
  Radio, New and search results. It could take over three seconds without
  saying anything.
- Station banners on Radio and New that Apple Music only calls "Listen Now"
  now start with the station name, for example "Holiday Hits, Listen Now". The
  name comes from Apple Music's own data. If that has no match, you still hear
  "Listen Now".
- 185 automated tests pass. Opening pages, card names, Home, End, Enter to
  play, favorites, playback times, volume and "Currently playing" were checked
  with NVDA in Apple Music 1.1795 on version 0.4.20. The three changes above
  were then run against Apple Music itself, not yet inside NVDA. Remove
  favorite and Suggest Less were not run live, so that nobody's library was
  changed. Braille was not checked.

## Changes in 0.4.20

- Fixes issue #4: Control+Up Arrow and Control+Down Arrow said "Volume
  control is not available" and changed nothing. Apple Music only has a
  volume slider while its Volume popup is open. The first press now opens
  that popup, takes the slider, closes the popup and returns focus to where
  you were. Later presses set the volume at once.
- The keys are never passed on to Apple Music, because in a track list that
  moves to another track (issue #3).
- "Currently playing" now needs the playing title followed by its artist.
  Before, "Song (Extended Mix)" was also marked while "Song" was playing.
  The check also reads much less of the player on every arrow key press.
- 182 automated tests pass. The volume, playback time and playing track code
  was also run against Apple Music 1.1795 with a track playing. Speech and
  braille in NVDA itself were not checked before release.

## Changes in 0.4.19

- Fixes issue #3: Control+Up Arrow and Control+Down Arrow now adjust the
  playback volume instead of moving to the previous or next track in a
  track list. The add-on sets the player's volume slider directly and
  announces the new volume as a percentage; if no volume control is
  exposed, it says "Volume control is not available."
- Also from issue #3: moving through an album or playlist track list with
  the arrow keys now adds "Currently playing" after the playing track.
  The match compares the row's title against the title text the player
  itself exposes in its transport bar; no title is guessed.
- Code audit clean: no network calls, no new dependencies, bounded UIA
  scans only, and the volume command writes only to the volume slider's
  RangeValue pattern (never the position slider).
- 178 automated tests pass and the package builds. No live NVDA or Apple
  Music checks were performed; both changes need a live check with a
  playing multi-track album or playlist before release.

## Changes in 0.4.18

- The add-on's help page now has a Keyboard shortcuts section listing every
  default shortcut in one table, the same table as the project README,
  requested in issue #2. Documentation only; no behaviour changes.
- 167 automated tests pass and the package builds. No live NVDA or Apple
  Music checks were performed; a help-page table needs no live check.

## Changes in 0.4.17

- Adds three shortcuts that announce playback time, requested in issue #1:
  Control+Shift+E announces the elapsed time, Control+Shift+R the remaining
  time, and Control+Shift+T the total track duration. Times are read from the
  player's position slider and spoken in words, for example "1 minute,
  5 seconds". When nothing is playing, NVDA says "No track is playing."
- 167 automated tests pass. No live NVDA or Apple Music checks were performed;
  the new announcements still need a live check with a playing track.

## Changes in 0.4.16

- The add-on package now carries this version's changes in its manifest, so
  the NVDA Add-on Store shows them as the version's What's new, the same text
  as this section. No behaviour changes in Apple Music.
- 153 automated tests pass. No new live NVDA or Apple Music checks were performed.

## Changes in 0.4.15

- Fixed: Enter on an album track did nothing. It double-clicked the track
  number, which Apple Music ignores. It now double-clicks the title, and falls
  back to the More menu if the title cannot be clicked safely.
- 153 automated tests pass. Before release, live checks showed in Apple Music
  that a double-click on the title or blank row space plays and on the track
  number or duration does not. The fixed add-on was installed in NVDA for the
  owner to test; speech and braille were not tested by the agent.

## Changes in 0.4.14

- Releases move from GitHub to Forgejo
  (https://git.serrebiradio.com/serrebi/AppleMusicNVDA). Download, source,
  and issue links now point there, including the URLs used for Add-on Store
  submissions. No code changes.
- 152 automated tests pass. No new live NVDA or Apple Music checks were performed.

## Changes in 0.4.13

- Last tested NVDA version is now 2026.3, the newest stable release, so the
  add-on ships on the Add-on Store's stable channel. NVDA 2027.1 alpha asks once
  to install it anyway. No code changes.

## Changes in 0.4.12

- Cloud releases now run the tests and publish the add-on with its checksum.
- 152 automated tests pass. No new live NVDA or Apple Music checks were performed.

## Changes in 0.4.10

- From player controls, favorite, remove favorite and Suggest Less find the
  player's More button by its ActionButton ID in one lookup instead of scanning
  nearby controls (about 1.1 seconds in user logs). The scan remains a fallback.
- NVDA stays silent while these commands move focus, including the player's
  Action button and song grouping; only the result is spoken.
- 152 automated tests pass. Live NVDA MCP verified player-route add, remove and
  Already a favorite with only the result spoken.

## Changes in 0.4.9

- Enter on a track no longer says Playing track.
- Favorite and Suggest Less start immediately and poll the menu every 50 ms
  instead of 100 to 200 ms. The menu and the return to the original control are
  no longer spoken (braille still follows focus); only the result is announced.
- Adds Control+Alt+Shift+Up to remove a favorite. It unchecks Favourite or
  invokes an explicit removal command, and says Not a favorite otherwise.
- 151 automated tests pass. Live NVDA MCP verified add, remove and Not a favorite
  with only the result spoken.

## Changes in 0.4.8

- Enter on a track row plays it by double-clicking a plain text cell of the row,
  about twice as fast as the More menu and without menu speech. The point comes
  from UI Automation and must hit-test back to that cell; the mouse pointer is
  restored. Hidden or covered rows fall back to the More menu.
- 146 automated tests pass. Live NVDA MCP: playlist Enter played in about 0.2
  seconds versus about 0.8 seconds through the menu.

## Changes in 0.4.7

- Adds Control+S: opens search and focuses the search field for typing, or
  focuses the field directly when search is already open. A previous query is
  selected so typing replaces it.
- Control+1 now opens Home like Control+2 and Control+3 open New and Radio,
  leaving focus on the page's first item. When the page is already open, they
  focus its first item directly, since Enter does nothing there.
- Replaces leaked internal card names such as
  AMP.Services.CommonModels.LiveRadioGridLockup with the real title from Apple
  Music's locally cached page data (for example Apple Music Hits), matched by
  section title and position with an exact count check. Falls back to the card's
  artists, or Live radio station.
- Adds cached titles to Top Picks Made for You cards (for example Your Essentials).
- 144 automated tests pass. Live NVDA MCP verified On Air Now names, Control+S,
  and Control+3 on an already open page.

## Changes in 0.4.6

- Skips known-closed Queue and Lyrics panels through their exact toggle controls,
  avoiding a full playlist-tree scan when F6 moves from Main content to Search.
- Refreshes remembered section controls before searching for track rows.
- Adds Control+1 to focus Home. Control+2 through Control+5 open New, Radio,
  Library, and Playlists. Control+6 opens Settings through the account menu.
- 132 automated tests pass. Live NVDA MCP: F6 to Search from a 14,363-track list
  took 0.123 seconds, down from 2.32; Control+2 through Control+6 verified.

## Changes in 0.4.5

- Makes Home and End announce the settled first or last playlist track instead
  of a stale name from Apple Music's recycled list row.
- Cancels the delayed refresh when focus changes again or Apple Music loses the
  foreground.
- 125 automated tests pass. Live NVDA MCP testing on NVDA 2027.1 verified Home
  and End in a 229-track playlist; Page Up and Page Down remained accurate.

## Changes in 0.4.4

- Labels the artist-only personalized card as "Made for You, featuring [artists]"
  when Apple exposes no title. Uses the observed SubtitleTextBlock identifier;
  no mix or station title is guessed from artists or list position.
- Excludes decorative private-use icon-font glyphs, including the reported
  supplementary-plane character, while preserving ordinary Unicode titles.
- 123 automated tests pass. Captured live data verified the subtitle fallback
  and preservation of named stations. Fresh speech/braille verification is pending.

## Changes in 0.4.3

- Reads text exposed inside Home grid cards to supplement category-only names.
- Removes repeated artwork/text labels and duplicate Home grouping announcements.
- Keeps original names when cards lack text, become unavailable, or exceed the
  bounded inspection limit. Sidebar entries and other pages retain their names.
- 117 automated tests passed. Subsequent user speech logs confirmed Home titles
  and removal of duplicate grouping announcements. Artist-only cards and an icon
  glyph found in those logs are addressed in 0.4.4.

## Changes in 0.4.2

- Enter on an album, radio-show album, or playlist track invokes its own More
  button, falling back to Shift+F10 when no unique usable button is exposed.
- Enter on More and other track child controls keeps its native action.
- Playback stays tied to the row focused when Enter was pressed, including
  while waiting for scrolling, and ignores menus arriving after its timeout.
- 96 automated tests pass, including the reported Find Your Harmony row label,
  menu isolation, multiple selections, child controls, and delayed playback.
- Live verification of these changes remains outstanding: the computer-use
  helper could not connect during development.

## Changes in 0.4.1

- Uses direct control lookup and refreshed remembered controls for faster F6.
- Shares ancestor information during fallback section discovery.
- Removes the 1,000-control limit and stops track classification after one usable row.
- Recognizes playlist tracks without a “Track 1” prefix and reveals offscreen rows.
- Detects changed first-track names when a page reuses its list control.
- Checks for arriving tracks sooner while allowing up to four seconds for loading.
- 83 automated tests pass; album and playlist click focus verified live.

## Changes in 0.4.0

- Adds automatic track-list focus and Enter/Numpad Enter playback.
- Scrolls partially visible tracks into view before opening their menus.
- Matches Play with a quoted song title and waits through Apple's popup-window
  transition while the menu is being created.
- Uses the observed TransportBar and Content containers to separate player
  controls from album/playlist header buttons.
- Recognizes Back, Skip Back, Repeat, Queue, Playing Next, and History correctly.
- Finds the player Action button from controls outside its ancestor chain.
- Recognizes Favorited/Favourited as an existing favorite without reversing it.
- Adds regression tests for these behaviors; 76 tests pass.

## Changes in 0.3.5

- Recognizes the live player identifiers, including RepeatButton and
  PlayQueueToggleButton. Do Not Repeat and Queue no longer become Main content.
- Keeps the Queue opener in Player, distinct from an open Queue panel.
- 62 automated tests pass. Live forward/reverse cycle verification is pending.

## Changes in 0.3.4

- Uses the live-inspected Sidebar_Home automation ID family and WinUI
  NavigationViewItem class to recognize sidebar entries exposed as list items.
  Home, library entries, and sidebar playlists no longer masquerade as page content.
- Recognizes Click to search and the Search_Button automation ID.
- Keeps player audio-quality, favorite and unnamed position controls in Player.
- Debug logging identifies section candidates to diagnose unsupported layouts.
- 60 automated tests pass. The sidebar and search identifiers were inspected in
  the live app; full section-cycle verification remains outstanding.

## Changes in 0.3.3

- Classifies Open Navigation and Close Navigation as Sidebar controls, preventing
  F6 from selecting the navigation opener as Main content.
- Rapid F6/Shift+F6 presses share the running discovery scan. The newest press
  chooses its direction; holding a key no longer continually restarts the scan.
  During discovery, repeated presses are coalesced into one section move.
- 56 automated tests pass, including rapid keypresses across multiple scan batches.
  Preference commands are unchanged from 0.3.2.

## Changes in 0.3.2

- Supports Apple's checkable Favourite and Suggest Less menu items through
  Toggle. It checks CurrentToggleState immediately before acting and never
  toggles an already-on or indeterminate item. Undo/removal labels remain protected.
- F6 scans in small time-limited batches instead of waiting 20 ms per element,
  stops when the next section is found, and excludes title-bar controls.
- Recognizes the collapsed Search and Sidebar buttons as navigation destinations.
- 54 automated tests pass, including checkable menu actions and early stopping
  in an 800-row navigation fixture. Live verification is recorded separately.

## Changes in 0.3.1

- Recognizes the player's More button under its actual accessible name, Action.
  A focused Action/More button opens directly without scanning for the player.
- Runs player discovery and section classification in scheduled steps so NVDA
  can process input and speech between reads. Individual UIA provider calls can
  still be slow; this is not a hard timeout on Windows accessibility calls.
- Treats Action as a player control and skips focusable wrapper groups and
  unnamed sliders as section-navigation destinations.
- Cancels older section scans when another F6/Shift+F6 request arrives and avoids
  moving focus if the user has moved it during a scan.
- 50 automated tests pass, including cases based on the reported Action button
  and track-wrapper focus. Live validation of this version is still required.

## Changes in 0.3.0

- Renamed the displayed add-on and package to Apple Music.
- Added F6 and Shift+F6 section navigation with focus memory.
- Added player More-menu discovery for both preference commands.
- Added support for a newly selected song when Control+L leaves focus in the player.
- Replaced the misleading no-playback announcement with a target-discovery failure.
- Expanded automated coverage to 45 tests. The new player and navigation behavior
  has not yet been verified end to end in the live Apple Music app.

## Changes in 0.2.0

- Fixed the invalid-parameter COM error while reading focus by building NVDA's
  required UIA property cache before constructing the NVDA object.
- Avoided retrying a failed initial focus lookup during cleanup and reporting
  that focus could not be restored when no focus change occurred.
- Added the Favorite shortcut, existing-favorite protection, and shared busy-state
  protection so the two commands cannot run concurrently.
- Added regression tests for the cache requirement, cleanup, and favorites.
