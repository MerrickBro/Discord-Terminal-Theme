# Discord Terminal Theme

A Discord theme built on [ClearVision V7](https://github.com/ClearVision/ClearVision-v7), restyled to match the retro CRT terminal look of [merrickbro.org](https://merrickbro.org).

Light blue `#b0e0ff` on dark `#080e16`, the IBM 3270 font, square frames, dashed dividers, `> ` prompts and a boot screen on startup.

Looking for Spotify? See [Spotify Terminal Theme](https://github.com/MerrickBro/Spotify-Terminal-Theme), the same look for Spicetify with colors that follow the album cover.

## --== Previews ==--

These are rendered from the theme file against mock Discord markup, so spacing can differ slightly from the real client.

| Voice and calls | Chat extras | Loading screen |
| --- | --- | --- |
| ![Voice](previews/voice.png) | ![Extras](previews/extras.png) | ![Loading](previews/loading.png) |

## --== Install ==--

1. Install [Vencord](https://vencord.dev) (BetterDiscord should also work, since the theme imports ClearVision's BetterDiscord file).
2. Download `MerrickBro-Terminal.theme.css`.
3. Put it in your themes folder:
   - Vencord on Windows: `%AppData%\Vencord\themes`
   - BetterDiscord on Windows: `%AppData%\BetterDiscord\themes`
4. In Discord, open Settings, then Themes, and enable **MerrickBro Terminal**.
5. Press `Ctrl+R` to reload.

### Auto-updating (Vencord)

Instead of downloading the file, add this link in Settings, Themes, Online Themes:

```
https://cdn.jsdelivr.net/gh/MerrickBro/Discord-Terminal-Theme@main/MerrickBro-Terminal.theme.css
```

If you added the older `terminal-theme` link, replace it with this one.

jsDelivr can take up to 12 hours to pick up a new version. Open the same link with `purge.jsdelivr.net` in place of `cdn.jsdelivr.net` to refresh it right away.

## --== Features ==--

- **Boot screen:** an ASCII banner and a loading readout play when Discord starts.
- **Status bars:** status shows as a flat bar instead of a dot. Online is solid, idle is dotted, Do Not Disturb has a cut, streaming has two cuts, offline is faded, and typing blinks.
- **Hollow everything:** buttons, switches, tabs, menus, badges, reactions and tooltips are square and outlined, never solid fills.
- **Glass panels:** the message bar, search bar, server list and account panel are dark, see-through tints. Only the search bar blurs what is behind it, to keep scrolling fast.
- **Code blocks:** a header shows the language, like `[ LUA ]` or `[ JS ]`, and falls back to `[ CODE ]`.
- **Voice:** a pulsing blue ring around whoever is speaking, square avatars, and framed call tiles.
- **Loading screen:** a looping boot log (`> connecting to gateway`, guilds, messages) above the tip, shown as terminal text.
- **Chat:** `> X is typing_`, `[3]` mention tags, square server pills, and `[ LINK ]` / `[ EMBED ]` labels.
- **Blocked users:** anyone you have blocked shows as **LOSER** with a joke avatar and profile. This only changes your own client. Delete the `BLOCKED USERS: LOSER` section to remove it.
- **Easter egg:** a faint scanline sweeps the screen every few minutes.

## --== Customizing ==--

The settings at the top of the file control the main toggles:

- `--boot-screen`: set to `none` to skip the boot screen.
- `--boot-length`: how long the boot screen plays.
- `--scanline-display`: set to `block` for a permanent scanline overlay, and raise `--scanline-opacity` above `0` (for example `0.25`) so it shows.
- `--background-image`: the chat background image.
- `--mb-blur`: the search bar blur. Set to `none` if Discord feels slow.
- `--mb-ch-voice`, `--mb-ch-forum`, `--mb-ch-news`, `--mb-ch-nsfw`, `--mb-ch-thread`, `--mb-ch-category`: channel list colors by type.
- `--mb-loser-face`: the avatar image used for blocked users.

## --== Notes ==--

- The theme matches Discord's exact hashed class names for speed. Discord updates can rename them, which breaks individual pieces until the theme is updated.
- The default background image loads from this repo's `assets` folder, already grayscale and dimmed so no live filter is needed. Set `--background-image` to use your own.
- Vencord may ask you to allow outside image hosts, such as the blocked-user GIF, the first time they load.

## --== Updating After a Discord Update ==--

When a piece stops matching after Discord updates, refresh the class list and convert the theme again.

1. In Discord, open DevTools (Ctrl+Shift+I) and run this in the Console to copy every current class name:
   ```js
   copy([...new Set([...document.styleSheets].flatMap(s=>{try{return [...s.cssRules].flatMap(r=>(r.selectorText||r.cssText||'').match(/[a-zA-Z][\w-]*_[\w-]{6}\b/g)||[])}catch(e){return []}}))].sort().join('\n'))
   ```
   Paste it into `classes.txt`.
2. Optional, for better matches: run `copy(document.documentElement.outerHTML)` on the screens that broke and save each as an `.html` file.
3. In the theme file, change each class that stopped matching to its name without the hash, for example `.usernameSpeaking_YUoOxm` to `[class*="usernameSpeaking_"]`. The script only converts selectors written this way and leaves exact class names as they are.
4. Convert:
   ```
   python3 tools/exact-classes.py MerrickBro-Terminal.theme.css out.theme.css --classes classes.txt --dom page.html
   ```
   It prints how many selectors were exact, converted or kept fuzzy.

Keep `classes.txt` and page dumps out of the repo. They contain your own account data.

## --== Credits ==--

- [ClearVision Team](https://github.com/ClearVision/ClearVision-v7) for the base theme.
- MerrickBro for the design and the site it is based on.
