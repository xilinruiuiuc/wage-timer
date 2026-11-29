# Wage Timer ✦

A hand-drawn, starry-night shift-pay tracker for the **Xiaomi Smart Band 9 Pro**.
Tap **start shift** when you clock in and watch your earnings tick up in real time, cent by cent, right on your wrist.

Built as a Xiaomi Vela quick app (`.rpk`) in JavaScript.

![All screens](docs/screens/overview.png)

**▶ [Try the live demo in your browser](https://YOUR-USERNAME.github.io/wage-timer/)**: a clickable replica of the app running on a virtual band.

<p align="center"><img src="docs/screens/on-shift.gif" width="310" alt="On shift: pay ticking up with a meteor shower"></p>

## Features

- **Live earnings**: the pay for the current shift updates every second, and a little `+ $0.01` floats up every time you earn another cent
- **Lifetime total**: the home screen shows everything you've earned across all shifts
- **First-run setup**: pick your hourly wage the first time you open the app (±$1 / ±25¢)
- **Fix a shift**: forgot to clock out? Move the start/end time in 1 min / 5 min / 10 min / 1 h steps. Shifts over 12 hours are flagged with *"forgot?"*
- **History**: every shift with its date, time range, length and pay. Tap one to fix it
- **Per-shift rate**: changing your wage only affects new shifts; old shifts keep the rate they were worked at
- **Starry night look**: twinkling stars, a meteor shower while you're on shift, hand-drawn highlights and buttons, and the Caveat handwriting font
- **Big, glanceable text**: amounts automatically shrink to fit as they get longer
- Everything is stored locally on the band. No phone or network needed while you work

## Screens

| | | |
| --- | --- | --- |
| <img src="docs/screens/setup.png" width="220"><br>**First launch**: pick your hourly wage | <img src="docs/screens/off.png" width="220"><br>**Off shift**: total earned so far | <img src="docs/screens/on.png" width="220"><br>**On shift**: live pay, elapsed time, total |
| <img src="docs/screens/fix.png" width="220"><br>**Fix a shift**: move start/end in 1m · 5m · 10m · 1h steps | <img src="docs/screens/history.png" width="220"><br>**History**: every shift, tap to fix | <img src="docs/screens/settings.png" width="220"><br>**Settings**: wage, erase all |

The screenshots come from the browser demo in [`docs/index.html`](docs/index.html), which uses the app's real art and layout.

## Build

Requirements: [Node.js](https://nodejs.org) (LTS).

```bash
bash get_font.sh   # download the Caveat font (once)
npm install        # install Xiaomi's aiot-toolkit
npm run build      # -> dist/com.xilin.wagetimer.debug.<version>.rpk
```

## Install on the band

Sideload the `.rpk` with a community tool such as **AstroBox** (desktop) over Bluetooth.
You'll need your band's AuthKey, which these tools can fetch from your Xiaomi account.
Installing a newer version replaces the old one and keeps your saved shifts.

## Project layout

```
src/
  manifest.json        app id, name, version, pages, permissions (designWidth 480)
  app.ux               app entry
  common/
    store.js           saved data (storage) + money / time helpers
    anim.js            JS-driven star twinkle and meteor motion
    art/               hand-drawn PNGs: stars, meteors, moon, highlights, buttons
    fonts/             Caveat.ttf (downloaded by get_font.sh, not committed)
  pages/
    index/             home: off shift / on shift
    review/            fix a shift (opened after clock out, or from history)
    history/           list of past shifts
    settings/          hourly wage, erase all
    setup/             first-run wage picker
tools/gen_images.py    draws every PNG in src/common/art from SVG
docs/
  index.html           browser demo (served by GitHub Pages)
  art/                 copy of the app's art used by the demo
  screens/             screenshots and GIF for this README
```

## Things I learned about Vela on the Band 9 Pro

Notes from getting this to look right on a real band:

- **Images are not scaled by `designWidth`.** CSS sizes and text are mapped from the 480px design width to the 336px screen, but `<image>` is drawn at its file's real pixel size. Full-screen backgrounds exported at 480×686 came out 1.43× too big. All art is now exported at real screen pixels, and large shapes are split into small images placed individually.
- **CSS opacity animations on images flicker** with white boxes. Stars now twinkle by swapping between three pre-drawn brightness images, and meteors move by updating `left`/`top` from a 10 fps JS timer.
- **Use opaque PNGs.** Every sprite has a solid black background that blends into the black screen, so no alpha channel is needed.
- **Long-press (`onlongpress`) wasn't reliable**, so destructive actions use tap-twice-to-confirm instead.
- **Fonts lack some symbols.** Characters missing from Caveat (like ✦) fall back to a system font with a different baseline, so the UI avoids them.

## Regenerating the art

```bash
python3 tools/gen_images.py   # needs rsvg-convert (librsvg)
```

## Credits

- Font: [Caveat](https://fonts.google.com/specimen/Caveat) by Impallari Type, SIL Open Font License 1.1
- Built with Xiaomi Vela quick app (`aiot-toolkit`)

## License

[MIT](LICENSE)
