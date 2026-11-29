// Animations driven by JS instead of CSS.
// (Animating image opacity with CSS made the band flicker with white boxes,
// so stars swap between 3 pre-drawn brightness images and meteors move by
// changing their left/top position.)

// The layout was designed on a 336px-wide canvas; the app uses designWidth 480.
export const K = 480 / 336

// Star brightness image for time t (ms).
// color: 'w' (white) or 'y' (yellow); period/delay in ms;
// size: on-screen size in px (12/14/16/18/22). The band draws images at their
// real pixel size, so there is one file per size.
export function starSrc(color, t, period, delay, size) {
  const p = ((t + delay) % period) / period
  const v = 0.5 - 0.5 * Math.cos(2 * Math.PI * p)   // smooth 0..1..0
  const level = v < 0.34 ? 0 : (v < 0.67 ? 1 : 2)
  return '/common/art/star_' + color + level + '_' + size + '.png'
}

// Position of a looping meteor at time t (ms).
// m = { x, y, dx, dy, period, delay, frac }  (x, y, dx, dy in 336-space)
// It flies during the first `frac` of each period and is hidden the rest.
export function meteor(t, m) {
  const p = ((t + m.period - (m.delay % m.period)) % m.period) / m.period
  if (p > m.frac) return { on: false, x: 0, y: 0 }
  const k = p / m.frac
  return {
    on: true,
    x: Math.round((m.x + m.dx * k) * K),
    y: Math.round((m.y + m.dy * k) * K)
  }
}
