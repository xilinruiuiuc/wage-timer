// Shared data + helpers used by every page.
import storage from '@system.storage'

const KEY = 'wage_timer_v2'
export const LONG_SHIFT_MS = 12 * 3600 * 1000 // warn after 12 hours

// Default data when nothing is saved yet
export function defaults() {
  return {
    setupDone: false, // has the first-run wage page been finished?
    wage: 15,        // current hourly wage
    running: false,  // is a shift in progress?
    startTs: 0,      // start time of the running shift (ms)
    shifts: []       // finished shifts: { start, end, wage }
  }
}

// Read saved data, then call cb(state)
export function load(cb) {
  storage.get({
    key: KEY,
    success: (data) => {
      let s = defaults()
      if (data) {
        try { s = Object.assign(s, JSON.parse(data)) } catch (e) {}
      }
      cb(s)
    },
    fail: () => cb(defaults())
  })
}

// Write data to the band
export function save(s) {
  storage.set({ key: KEY, value: JSON.stringify(s) })
}

// Money for one finished shift (each shift keeps its own wage)
export function shiftPay(sh) {
  return Math.max(0, sh.end - sh.start) / 3600000 * sh.wage
}

// Money for all finished shifts
export function totalPay(s) {
  let sum = 0
  for (let i = 0; i < s.shifts.length; i++) sum += shiftPay(s.shifts[i])
  return sum
}

// ---------- formatting ----------
export function pad(n) {
  return n < 10 ? '0' + n : '' + n
}

// 1234.5 -> "$1,234.50"
export function money(x) {
  const parts = x.toFixed(2).split('.')
  parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ',')
  return '$' + parts.join('.')
}

// Same, but drops the cents once the amount reaches $1,000.
// "$1,234.56" is nine characters and has to shrink to fit the screen; "$1,234"
// is six and stays big. Only used for the two headline figures.
export function moneyBig(x) {
  if (x < 1000) return money(x)
  const whole = String(Math.round(x)).replace(/\B(?=(\d{3})+(?!\d))/g, ',')
  return '$' + whole
}

// ms -> "01:23:45"
export function hms(ms) {
  const sec = Math.floor(Math.max(0, ms) / 1000)
  return pad(Math.floor(sec / 3600)) + ':' + pad(Math.floor((sec % 3600) / 60)) + ':' + pad(sec % 60)
}

// ms -> "5:21:08" (hours not padded)
export function elapsed(ms) {
  const sec = Math.floor(Math.max(0, ms) / 1000)
  return Math.floor(sec / 3600) + ':' + pad(Math.floor((sec % 3600) / 60)) + ':' + pad(sec % 60)
}

// current time -> "6:54" (12-hour, no AM/PM, like a watch face)
export function clockNow() {
  const d = new Date()
  let h = d.getHours() % 12
  if (h === 0) h = 12
  return h + ':' + pad(d.getMinutes())
}

// ms -> "7h 30m"
export function hm(ms) {
  const min = Math.round(Math.max(0, ms) / 60000)
  return Math.floor(min / 60) + 'h ' + (min % 60) + 'm'
}

// timestamp -> "9:05 PM"
export function clock(ts) {
  const d = new Date(ts)
  let h = d.getHours()
  const ap = h >= 12 ? 'PM' : 'AM'
  h = h % 12
  if (h === 0) h = 12
  return h + ':' + pad(d.getMinutes()) + ' ' + ap
}

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

// timestamp -> "Nov 28"
export function day(ts) {
  const d = new Date(ts)
  return MONTHS[d.getMonth()] + ' ' + d.getDate()
}
