# Basileous for OBS Studio

[Basileous](https://basileous.com) Dark and Basileous Light for OBS Studio: an oxblood stain with blood-red accents, and a stained-cream light version. Square corners throughout.

Both are styles of OBS's own Yami theme, which is how OBS recommends building custom themes, so every part of OBS stays styled, including dialogs and docks.

## Requirements

OBS Studio 30.2 or newer. Older versions use a different theme format.

## Install

1. Download `Basileous_Dark.ovt` and `Basileous_Light.ovt` from the [`themes`](themes) folder (or the release zip).
2. Put them in your OBS themes folder. Create the `themes` folder if it isn't there.

   | System | Folder |
   |--------|--------|
   | Windows | `%APPDATA%\obs-studio\themes` |
   | macOS | `~/Library/Application Support/obs-studio/themes` |
   | Linux | `~/.config/obs-studio/themes` |
   | Linux (Flatpak) | `~/.var/app/com.obsproject.Studio/config/obs-studio/themes` |

3. Restart OBS.
4. Open **Settings → Appearance**, set **Theme** to **Yami** and **Style** to **Basileous Dark** or **Basileous Light**.

## Colours

Every colour comes from the [Basileous specification](https://basileous.com/spec/):

| Where | Colour |
|-------|--------|
| Docks and lists | Stain |
| Window and side areas | Dark |
| Preview | Darker |
| Inputs and popups | Panel |
| Selected scenes, sources and menu items | Oxblood |
| Focus, selected tab, main buttons | Blood |
| Disabled and secondary text | Muted |
| Audio meters | Absinthe, Gold and Blood |

OBS needs more in-between shades than the spec's 16 colours (hover states, borders, meter backgrounds). OBS themes can't use transparency, so those are solid blends of two spec colours, such as Muted at 30% over Stain. No other colours are used.

## Building

The `.ovt` files are generated. To change them, edit `scripts/build.py` and run:

```sh
python3 scripts/build.py
```

## Licence

[MIT](LICENSE)
