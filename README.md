# Wage Timer ✦

A hand-drawn, starry-night shift-pay tracker for the **Xiaomi Smart Band 9 Pro**.
Tap **start shift** when you clock in and watch your earnings tick up in real time, cent by cent, right on your wrist.

Built as a Xiaomi Vela quick app (`.rpk`) in JavaScript.

![All screens](docs/screens/overview.png)

<p align="center"><img src="docs/screens/on-shift.gif" width="310" alt="On shift: pay ticking up with a meteor shower"></p>

> The clickable browser demo at [xilinruiuiuc.github.io/wage-timer](https://xilinruiuiuc.github.io/wage-timer/) still shows the earlier (v3) design. The screenshots here are the current v4 look.

## Features

- **Live earnings**: the pay for the current shift updates every second, and a little `+ $0.01` floats up every time you earn another cent
- **Lifetime total**: the home screen shows everything you've earned across all shifts
- **Big numbers that stay big**: amounts pick a font size by length so they always fit, and from **$1,000** up the cents are dropped (`$1,234`, not `$1,234.56`) so the figure doesn't have to shrink. The yellow highlighter under it resizes to match
- **First-run setup**: pick your hourly wage the first time you open the app (±$1 / ±25¢)
- **Fix a shift**: forgot to clock out? Move the start/end time in 1 min / 5 min / 10 min / 1 h steps. Shifts over 12 hours are flagged with *"forgot?"*
- **History**: every shift with its date, time range, length and pay. Tap one to fix it
- **Per-shift rate**: changing your wage only affects new shifts; old shifts keep the rate they were worked at
- **Starry night look**: twinkling stars, a meteor shower while you're on shift, constellations, hand-drawn box buttons and highlights, all in one handwriting font (Caveat Brush)
- **Reachable on the wrist**: the layout sits clear of the band's bottom gesture strip, so *history* and *settings* are easy to tap
- Everything is stored locally on the band. No phone or network needed while you work

## Screens

| | | |
| --- | --- | --- |
| <img src="docs/screens/setup.png" width="220"><br>**First launch**: pick your hourly wage | <img src="docs/screens/off.png" width="220"><br>**Off shift**: total earned so far | <img src="docs/screens/on.png" width="220"><br>**On shift**: live pay, elapsed time, total |
| <img src="docs/screens/fix.png" width="220"><br>**Fix a shift**: move start/end in 1m · 5m · 10m · 1h steps | <img src="docs/screens/history.png" width="220"><br>**History**: every shift, tap to fix | <img src="docs/screens/settings.png" width="220"><br>**Settings**: wage, erase all |

The screenshots are rendered from the app's real art and layout (sample data: $15.50 / hr).

## Build

Requirements: [Node.js](https://nodejs.org) (LTS).

```bash
bash get_font.sh   # download the fonts (once)
npm install        # install Xiaomi's aiot-toolkit
npm run build      # -> dist/com.xilin.wagetimer.debug.<version>.rpk
```

`node_modules` is platform specific, so run `npm install` and `npm run build` on the same OS (for example your Mac's own terminal, not a Linux VM).

## Install on the band

Sideload the `.rpk` with a community tool such as **AstroBox** over Bluetooth.
You'll need your band's AuthKey, which these tools can fetch from your Xiaomi account.
Installing a newer version replaces the old one and keeps your saved shifts.

Bump `versionCode` in `src/manifest.json` for every build you install. If it stays the same, the band may keep showing the old app icon. If it still looks stale, uninstall the app on the band and install it again.

## Project layout

```
src/
  manifest.json        app id, name, version, pages, icon (designWidth 480)
  app.ux               app entry
  common/
    store.js           saved data (storage) + money / time helpers
    anim.js            JS-driven star twinkle and meteor motion
    art/               hand-drawn PNGs: stars, meteors, moon, constellations,
                       highlights, box buttons, app icon (logo.png)
    fonts/             Caveat Brush (downloaded by get_font.sh, not committed)
  pages/
    index/             home: off shift / on shift
    review/            fix a shift (opened after clock out, or from history)
    history/           list of past shifts
    settings/          hourly wage, erase all
    setup/             first-run wage picker
tools/gen_images.py    draws the PNGs in src/common/art from SVG
docs/
  index.html           browser demo (served by GitHub Pages, v3 look)
  art/                 copy of the older art used by the demo
  screens/             screenshots and GIF for this README
```

## Things I learned about Vela on the Band 9 Pro

Notes from getting this to look right on a real band:

- **Images are not scaled by `designWidth`.** CSS sizes and text are mapped from the 480px design width to the 336px screen, but `<image>` is drawn at its file's real pixel size. Art is exported at real screen pixels, then placed with design-unit `left`/`top`/`width`/`height`.
- **CSS opacity animations on images flicker** with white boxes. Stars now twinkle by swapping between three pre-drawn brightness images, and meteors move by updating `left`/`top` from a 10 fps JS timer.
- **Use opaque PNGs.** Every sprite has a solid black background that blends into the black screen, so no alpha channel is needed.
- **Long-press (`onlongpress`) wasn't reliable**, so destructive actions use tap-twice-to-confirm instead.
- **Fonts lack some symbols.** Characters missing from the font (like ✦) fall back to a system font with a different baseline, so the UI avoids them.
- **Text boxes only collide by their ink.** Line boxes are transparent, so big and small text can overlap as boxes as long as the glyphs don't touch. That freed enough vertical room to lift everything off the bottom edge.
- **Different font sizes can share one baseline.** Caveat Brush puts its baseline 0.96 em below the top of the box, so setting `top = baseline − size × 0.96` keeps the money, and the highlighter under it, fixed while the size changes.
- **Something near the bottom edge can't be tapped.** The strip along the bottom of the band is used for the system swipe gesture, so anything you need to tap stays well above it.

## Regenerating the art

```bash
python3 tools/gen_images.py   # needs rsvg-convert (librsvg)
```

## Credits

- Font: [Caveat Brush](https://fonts.google.com/specimen/Caveat+Brush) by Impallari Type, SIL Open Font License 1.1
- Built with Xiaomi Vela quick app (`aiot-toolkit`)

## License

[MIT](LICENSE)
