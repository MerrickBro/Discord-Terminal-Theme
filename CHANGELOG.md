# Changelog

## 3.3.2
- The repo is now `Discord-Terminal-Theme`. The `@source` link, the default background image and the auto-update link point to the new name. If you added the older `terminal-theme` link in Vencord, replace it.
- README links to the new Spotify Terminal Theme.

## 3.3.1
- Performance: removed the theme health tag. Its page-wide `:has()` checks made every DOM change about 6x slower to restyle (199 ms vs 30 ms in a page-dump benchmark).
- Blocked-message detection is back to the exact icon path only.

## 3.3.0
- Channel list colors by type: text stays blue, voice and stage are amber, forums and media are lavender, announcements are pink, age-restricted channels are red, threads are dim lavender and category headers are mint.
- Selected, unread, muted, connected and hovered channels keep their normal state colors.
- Colors are variables (`--mb-ch-voice`, `--mb-ch-forum`, `--mb-ch-news`, `--mb-ch-nsfw`, `--mb-ch-thread`, `--mb-ch-category`).

## 3.2.7
- Code blocks show their `[ CODE ]` / language header and `$ ` prompt again. Discord now wraps code in an extra container, which also left an empty gap above the text. The copy button sits in the header bar.
- Theme health: if Discord renames the title bar, server list, channel list or user panel classes, a red `[ THEME NEEDS UPDATE: ... ]` tag appears at the top naming what broke.
- Blocked-message detection also accepts a single-path blocked icon, so a redrawn icon still triggers LOSER. Ignored users (multi-path eye icon) stay excluded.
- Removed the last fuzzy class selectors from the server list, voice and folder rules. Dead rules for classes Discord no longer ships were dropped, and the voice "speaking" prompt now uses `usernameSpeaking`.

## 3.2.6
- Status bars also read Discord's status label (Online, Idle, Do Not Disturb, Streaming, Offline), so a future color change in Discord no longer turns them grey.
- Added `tools/exact-classes.py`, which converts fuzzy class selectors to Discord's exact class names from a fresh class list.
- README: steps for updating the theme after a Discord update.

## 3.2.5
- Idle status bars show the idle color again. Discord changed its idle color to `#ffc04e`, so they had fallen back to grey.

## 3.2.4
- Settings, Ignore & Block: LOSER only applies to the Blocked accounts list, not Ignored accounts.

## 3.2.3
- LOSER only applies to blocked users. Ignored users keep their real name and profile.
- Profiles check for the plain "You blocked them" banner, which has no Unignore link. Collapsed messages check for the blocked icon instead of the ignored one.

## 3.2.2
- The Favorites button in the server list shows its star again instead of the Discord logo.

## 3.2.1
- The "Invite to Voice" call tile matches the user tiles: square, hollow and framed.

## 3.2.0
- Call tiles are square and hollow, with the user's profile gradient as a thin frame and a soft inner glow.
- Avatars on call tiles are square, fill 45% of the tile height and hide their decoration.

## 3.1.4
- Performance: the server list uses a plain dark tint instead of a blur.
- The unread `*` markers on servers and DMs no longer blink. Blinking repainted the server list several times a second.

## 3.1.3
- Voice avatars drop the leftover colored frame after joining a channel. Only the speaking pulse draws a ring.

## 3.1.2
- Soundboard headers lose the solid light blue fill, which came from the section wrapper.
- The class rewrite was checked against a full Discord page. Every element now gets the same theme rules as in 3.0.5, which restores round avatars in a few spots, the voice badge and a divider color.

## 3.1.1
- Loading screen: fixed after the 3.1.0 class rewrite, and it now plays a boot log (`> MERRICKBRO v3.1.1`, gateway, guilds, messages) above the tip.
- Channel mentions like `# general` are tinted terminal tags like user mentions, instead of solid light blue.
- Soundboard section headers (Favorites, Top Sounds) are dark with a thin frame instead of a solid fill.
- The class rewrite now also matches classes from the same Discord module when a rule names several parts of one component.

## 3.1.0
- Performance: about 1,170 loose class matches like `[class*="wrapper_"]` are now exact Discord class names. Loose matches made Discord recheck large parts of the page on every class change, which caused the scroll and hover lag.
- Profile rules use the `user-profile-*` class names directly.

## 3.0.5
- Performance: the background image now ships already grayscale and dimmed (`assets/background-gray.jpg`), so Discord no longer runs a live filter on it while you scroll.
- The message bar no longer blurs the messages scrolling behind it.
- Profile popouts and the profile modal no longer use a `fixed` background.

## 3.0.4
- Performance: rules that recolored every element inside a button, tab, badge or menu item now only reach three levels down. The biggest one, the dark-text pass for filled controls, was the top cost in a style recalculation profile.
- The new messages bar rules only match its own children.

## 3.0.3
- Performance: no blur on panels that sit over scrolling content (account panel, message hover menu, new messages bar). They use a darker tint instead.
- New `--mb-blur` setting. Set it to `none` to turn off every blur.
- DM rows no longer change layout on hover, and each row is contained so hovering one doesn't re-lay out the list.
- The main background no longer uses `fixed` attachment.

## 3.0.2
- Performance: removed or narrowed the heaviest `:has()` selectors (code block labels, message bar, loading screen, status bars, blocked-user profiles).
- Removed the full-screen flicker from the easter egg, since filtering the whole app caused repaints. The scanline sweep stays.
- Links point to the renamed repo, `terminal-theme`.

## 3.0.1
- The background image now lives in the repo (`assets/background.jpg`), so its link no longer expires.

## 3.0.0
- Renamed to MerrickBro Terminal. The file is now `MerrickBro-Terminal.theme.css`.
- Still built on ClearVision V7, which is credited in the header and README.

## 2.7.0
- Server pills are thin square bars, and the selected one glows.
- Mention badges are hollow red tags like `[3]`.
- Reactions brighten on hover, and the count is blue.
- The typing indicator reads `> X is typing_` without the bouncing dots.
- Scrollbars stay dim until hovered.
- Embeds get a dashed frame with a `[ LINK ]` or `[ EMBED ]` label.
- Easter egg: a scanline sweep and CRT flicker every 3 minutes.

## 2.6.1
- Avatars in voice channels and on call tiles are square.

## 2.6.0
- Voice: a pulsing light blue ring around whoever is speaking replaces the green ring.
- Loading screen: terminal-style connecting text and tips replace the spinner.

## 2.5.0 - 2.5.2
- The LOSER override applies to every blocked user instead of one hardcoded user.
- It covers the DM list, all three profile views, the start of a DM, expanded blocked messages and the Blocked accounts list in Settings.

## 2.4.7 - 2.4.13
- Added a user override section with a joke name, avatar GIF, banner, profile text and chat touches.

## 2.4.6
- Fixed status bars turning back into circles after a status change.

## 2.4.5
- Removed the frame and the `[ IMG ]` label from image attachments.

## 2.4.4
- Code block headers show the language, like `[ LUA ]` or `[ JS ]`.

## 2.4.3
- Code blocks are a single square frame with a dark tinted header.

## 2.4.2
- The "new messages" and "jump to present" bars are hollow with a blur.

## 2.4.1
- Vencord plugin switches match the Discord switches.

## 2.4.0 and earlier
- Hollow square switches, permissions, quick menu, new messages line and server folders.
- Glass message bar, search bar and server list.
- Status bar styles for online, idle, Do Not Disturb, streaming, offline and typing.
- Hollow buttons, selected tabs, bot tags, pinned messages and screen share.
- Boot screen, palette, 3270 font, dashed dividers and the base terminal look.
