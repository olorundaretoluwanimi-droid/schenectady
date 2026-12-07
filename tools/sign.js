// ── Episode 9 motion graphics: the GE sign as the film's fixed point of view ─────────────────────────────
// The sign is drawn as bulbs. Its lit share is a gauge: lit bulbs = people working under it ÷ 32,400 (the 1950 peak).
// Bulbs go out in a fixed random order, so a smaller workforce reads as dead bulbs scattered across the letters.
const PEAK = 32400, BULB = { warm: '#FFE3A6', glow: 'rgba(255,196,110,', off: '#3a3129' };
const BCACHE = {};
function bulbsFor(key, draw, w, h, step) {   // sample bulb positions inside shapes drawn by draw(g) on a w×h canvas
  if (BCACHE[key]) return BCACHE[key];
  const c = mk(w, h), g = c.getContext('2d'); g.fillStyle = '#fff'; draw(g); const d = g.getImageData(0, 0, w, h).data, P = [], R = rnd(91);
  for (let y = step / 2; y < h; y += step) for (let xx = step / 2; xx < w; xx += step) if (d[(Math.floor(y) * w + Math.floor(xx)) * 4 + 3] > 128) P.push({ x: xx, y, r: R() });
  return (BCACHE[key] = P);
}
function signBulbs() {   // the sign: GENERAL ELECTRIC in serif capitals + the GE roundel above the middle
  return bulbsFor('sign', g => {
    g.font = '700 150px Sans'; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.fillText('GENERAL ELECTRIC', 800, 420);
    g.lineWidth = 16; g.strokeStyle = '#fff'; g.beginPath(); g.arc(800, 150, 120, 0, 7); g.stroke();
    g.font = 'italic 400 150px SerifI'; g.fillText('GE', 790, 200);
  }, 1600, 450, 11);
}
function drawBulbs(P, X, Y, sc, lit, t, o = {}) {   // lit: share 0..1 (or a function of the bulb); o.sweep: left→right lighting 0..1
  const R = 2.6 * sc * (o.size || 1); x.save();
  for (const b of P) {
    let on = typeof lit === 'function' ? lit(b) : b.r < lit;
    if (o.sweep != null) on = on && (b.x / 1600) < o.sweep * 1.08 - .04;
    const px = X + b.x * sc, py = Y + b.y * sc;
    if (on) { const fl = .85 + .15 * Math.sin(t * 9 + b.r * 50); x.fillStyle = BULB.glow + (.18 * fl) + ')'; x.beginPath(); x.arc(px, py, R * 3.2, 0, 7); x.fill();
      x.fillStyle = o.col || BULB.warm; x.beginPath(); x.arc(px, py, R, 0, 7); x.fill(); }
    else { x.fillStyle = BULB.off; x.beginPath(); x.arc(px, py, R * .8, 0, 7); x.fill(); }
  }
  x.restore();
}
function nightSky(top = '#0b0c12', bot = '#1d1712') { const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); x.fillStyle = g; x.fillRect(0, 0, W, H); }
function building37(X, Y, w, h, lit, t) {   // the roof line and windows of Building 37; windows light with the same gauge
  x.fillStyle = '#17120e'; x.fillRect(X, Y, w, h); x.fillStyle = '#211a14'; x.fillRect(X - 10, Y - 14, w + 20, 16);
  const cols = 26, rows = 5, R = rnd(7);
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const on = R() < lit * .9; x.fillStyle = on ? 'rgba(255,210,140,.55)' : 'rgba(60,50,40,.6)';
    x.fillRect(X + 24 + c * (w - 48) / cols, Y + 30 + r * (h - 40) / rows, (w - 48) / cols * .55, (h - 40) / rows * .55); }
}
const workerFmt = v => num(Math.round(v / 100) * 100 === v ? v : Math.round(v));
function sSign(t, s) {   // a chapter card: the year, the sign gauge, and the count of people under it
  const l = t - s.t0, from = s.from ?? s.n, n = s.n, k = eo(seg(l, .5, 2.1)), v = lerp(from, n, k), lit = v / PEAK;
  nightSky(); building37(260, 620, 1400, 460, s.n == null ? .2 : lit, t);
  const P = signBulbs(), sc = 1400 / 1600; drawBulbs(P, 260, 150, sc, s.n == null ? 0 : lit, t, s.sweep ? { sweep: seg(l, s.sweep[0], s.sweep[1]) } : {});
  // girders under the sign
  x.save(); x.strokeStyle = '#2c241c'; x.lineWidth = 3; for (let i = 0; i <= 14; i++) { const xx = 300 + i * 95; hair(xx, 520, xx, 606, '#2c241c', 3); } hair(290, 560, 1630, 560, '#2c241c', 2); x.restore();
  shade(0, 640, W, 440, .35);
  if (s.year) drop(String(s.year), 960, 860, t, s.t0 + .25, { s: 190, al: 'center', f: 'Mono', w: 600, c: C.cream, sh: 'rgba(0,0,0,.9)', id: 'yr' });
  if (s.title) txt(s.title, 960, 940, { s: 40, w: 500, al: 'center', a: seg(l, .9, 1.5), sh: 'rgba(0,0,0,.9)', id: 'ttl' });
  if (s.n != null) { const a = seg(l, .6, 1.1); x.save(); x.globalAlpha = a; shade(1440, 40, 440, 120, .8); x.fillStyle = C.red; x.fillRect(1440, 40, 5, 120); x.restore();
    txt(num(Math.round(v)), 1470, 118, { s: 64, f: 'Mono', w: 600, c: C.cream, a, id: 'cnt' });
    txt('PEOPLE WORKING UNDER THE SIGN', 1470, 148, { s: 15, f: 'Mono', w: 600, ls: 2, c: C.dim, a }); }
  srcTag(s.tag, 60, 1040, seg(l, 1.2, 1.8) * .85);
}
function counter(s, t) {   // the corner gauge on every picture scene: a strip of 20 bulbs + the count for this chapter
  if (s.cnt == null || ['sign', 'title', 'end', 'card'].includes(s.type)) return;
  x.save(); x.globalAlpha = .92; shade(W - 330, 24, 306, 62, .82); x.fillStyle = C.red; x.fillRect(W - 330, 24, 4, 62);
  txt(num(s.cnt), W - 312, 62, { s: 30, f: 'Mono', w: 600, c: C.cream });
  txt('UNDER THE SIGN', W - 312, 80, { s: 12, f: 'Mono', w: 600, ls: 2, c: C.dim });
  const on = Math.round(20 * s.cnt / PEAK);
  for (let i = 0; i < 20; i++) { const bx = W - 160 + (i % 10) * 13, by = 44 + Math.floor(i / 10) * 18; x.fillStyle = i < on ? BULB.warm : BULB.off; x.beginPath(); x.arc(bx, by, 4, 0, 7); x.fill(); }
  x.restore();
}
function sScanTV(t, s) {   // 1928: a picture arriving line by line in a small, flickering, neon-orange receiver window
  const l = t - s.t0, img = IM[s.img]; ground();
  if (s.bg) { cover(IM[s.bg], 0, 0, W, H, { z: 1.12, grade: 'b' }); shade(0, 0, W, H, .82); }
  const bw = s.w || 720, bh = s.h || 540, X = (W - bw) / 2, Y = 150;
  x.save(); x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 40; x.fillStyle = '#3b2a1c'; rr(X - 60, Y - 60, bw + 120, bh + 150, 18); x.fill(); x.shadowBlur = 0;
  x.fillStyle = '#5a4128'; rr(X - 44, Y - 44, bw + 88, bh + 88, 10); x.fill(); x.restore();
  x.fillStyle = '#070504'; x.fillRect(X, Y, bw, bh);
  const lines = 48, pass = s.pass || 2.4, k = l / pass, done = Math.floor(k), cur = k - done;
  const off = mk(bw, bh), g = off.getContext('2d');
  if (img) { const sc = Math.max(bw / img.width, bh / img.height) * (s.z || 1.05), sw = bw / sc, sh = bh / sc;
    g.filter = 'grayscale(1) contrast(1.25) brightness(1.1)'; g.drawImage(img, (img.width - sw) * (s.fx ?? .5), (img.height - sh) * (s.fy ?? .5), sw, sh, 0, 0, bw, bh); g.filter = 'none';
    g.globalCompositeOperation = 'multiply'; g.fillStyle = '#ff9a5a'; g.fillRect(0, 0, bw, bh); g.globalCompositeOperation = 'source-over'; }
  const shown = done >= 1 ? lines : Math.floor(cur * lines), lh = bh / lines, fl = .78 + .22 * Math.abs(Math.sin(t * 31));
  x.save(); x.globalAlpha = fl; for (let i = 0; i < shown; i++) x.drawImage(off, 0, i * lh, bw, lh * .8, X, Y + i * lh, bw, lh * .8);
  if (done >= 1) { const yy = Y + (cur * lines | 0) * lh; x.fillStyle = 'rgba(255,190,120,.25)'; x.fillRect(X, yy, bw, lh); }
  else { const yy = Y + shown * lh; x.fillStyle = 'rgba(255,200,140,.8)'; x.fillRect(X, yy, bw, 2); }
  x.restore();
  for (let i = 0; i < 3; i++) { x.fillStyle = '#2a1d12'; x.beginPath(); x.arc(X + bw / 2 - 120 + i * 120, Y + bh + 60, 16, 0, 7); x.fill(); }
  if (s.cap) capPill(s.cap, X - 60, Y + bh + 160);
  srcTag(s.tag, 60, 60, .85); items(t, s, s.items);
}
function riverPath(t0) { x.beginPath(); x.moveTo(-50, 640); x.bezierCurveTo(400, 560, 700, 720, 1000, 600); x.bezierCurveTo(1300, 480, 1600, 560, 1980, 470); }
function sIlium(t, s) {   // 1952: a map of the river city; SCHENECTADY retypes to ILIUM; the two banks get their names
  const l = t - s.t0; x.fillStyle = '#E7DCC2'; x.fillRect(0, 0, W, H);
  x.save(); x.globalAlpha = .1; x.globalCompositeOperation = 'multiply'; x.fillStyle = GRAIN[Math.floor(t * 30) % 6]; x.fillRect(0, 0, W, H); x.restore();
  x.save(); riverPath(); x.strokeStyle = '#9db3b9'; x.lineWidth = 90; x.lineCap = 'round'; x.stroke(); x.strokeStyle = '#7f989e'; x.lineWidth = 2; x.stroke(); x.restore();
  const R = rnd(4); x.fillStyle = 'rgba(70,55,40,.35)';
  for (let i = 0; i < 260; i++) { const px = 140 + R() * 1640, py = 120 + R() * 860, ry = 640 - 120 * Math.sin(px / 400) * .3; if (Math.abs(py - (600 + (px < 1000 ? 30 : -60))) < 110) continue; x.fillRect(px, py, 18 + R() * 30, 10 + R() * 22); }
  const sw = s.swap ?? 3.0, a = clamp(1 - seg(l, sw, sw + .5) * 2);
  if (l < sw + .25) typed('SCHENECTADY', 960, 360, t, s.t0 + .4, 1.0, { s: 84, c: C.ink, al: 'center' });
  else typed('ILIUM', 960, 360, t, s.t0 + sw + .3, .6, { s: 110, c: '#7a1d14', al: 'center' });
  if (l > sw - .3 && l < sw + .3) { x.save(); x.strokeStyle = '#7a1d14'; x.lineWidth = 8; hair(640, 334, 1280, 334, '#7a1d14', 8); x.restore(); }
  txt('MOHAWK RIVER', 1300, 545, { s: 22, f: 'Mono', w: 600, ls: 6, c: '#5f7a80', a: seg(l, .3, .8) });
  if (s.banks) { txt('THE MANAGERS AND ENGINEERS', 960, 200, { s: 30, f: 'Mono', w: 600, ls: 4, c: C.ink, al: 'center', a: seg(l, s.banks, s.banks + .5), id: 'b1' });
    txt('THE HOMESTEAD: EVERYONE THE MACHINES REPLACED', 960, 900, { s: 30, f: 'Mono', w: 600, ls: 4, c: C.ink, al: 'center', a: seg(l, s.banks + 1.2, s.banks + 1.7), id: 'b2' }); }
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}
function slogBulbs(word) { return bulbsFor('w_' + word, g => { g.font = '700 170px Sans'; g.textAlign = 'center'; g.fillText(word, 800, 190); }, 1600, 240, 10); }
function sSlogan(t, s) {   // THE CITY THAT / LIGHTS AND HAULS / THE WORLD in bulbs; s.dark = a word whose bulbs go out
  const l = t - s.t0; nightSky('#0a0a0d', '#17120e');
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.08, 1.14, LK(t, s)), grade: 'b' }); shade(0, 0, W, H, .82); }
  const rows = [['THE', 'CITY', 'THAT'], ['LIGHTS', 'AND', 'HAULS'], ['THE', 'WORLD']], sc = .5;
  rows.forEach((ws, r) => { const widths = ws.map(w => measure(w, { s: 85, w: 700 }) + 50), tot = widths.reduce((a, b) => a + b, 0); let cx = W / 2 - tot / 2;
    ws.forEach((w, i) => { const P = slogBulbs(w), cw = widths[i], X = cx + cw / 2 - 800 * sc, Y = 200 + r * 200, on = seg(l, .2 + (r * 3 + i) * .18, .5 + (r * 3 + i) * .18);
      let lit = on; if (s.dark === w) lit = on * (1 - seg(l, s.darkAt ?? 2.5, (s.darkAt ?? 2.5) + 2.2));
      drawBulbs(P, X, Y, sc, b => b.r < lit, t, { size: 1.5, col: s.dark === w && lit < 1 ? '#ffd7a0' : undefined }); cx += cw; }); });
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}
function stoneTex(X, Y, w, h) { const g = x.createLinearGradient(X, Y, X + w, Y + h); g.addColorStop(0, '#8c8a85'); g.addColorStop(1, '#5d5b57'); x.fillStyle = g; x.fill();
  x.save(); x.clip(); x.globalAlpha = .35; x.drawImage(SPECK, X, Y, w, h); x.restore(); }
function sTomb(t, s) {   // 1986: the "100 years" slab; its top rounds into a headstone
  const l = t - s.t0; nightSky('#16130f', '#0e0c0a'); const k = eio(seg(l, s.morph ?? 2.5, (s.morph ?? 2.5) + 2.5));
  const X = 560, Y = 260, w = 800, h = 560, arc = k * 260;
  x.save(); x.translate(W / 2, Y + h); x.rotate(-k * 2.5 * Math.PI / 180); x.translate(-W / 2, -(Y + h));
  x.beginPath(); x.moveTo(X, Y + h); x.lineTo(X, Y + arc * .9); x.quadraticCurveTo(X, Y - arc * .1, X + w / 2, Y - arc * .12); x.quadraticCurveTo(X + w, Y - arc * .1, X + w, Y + arc * .9); x.lineTo(X + w, Y + h); x.closePath();
  x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 50; x.fillStyle = '#6f6d68'; x.fill(); x.shadowBlur = 0; stoneTex(X, Y - 40, w, h + 40);
  const carve = (str, yy, fs) => { txt(str, W / 2 + 2, yy + 2, { s: fs, w: 700, al: 'center', c: 'rgba(255,255,255,.18)' }); txt(str, W / 2, yy, { s: fs, w: 700, al: 'center', c: '#2c2a27', id: 'tb' + yy }); };
  carve('GENERAL ELECTRIC', Y + 180, 64); carve('100 YEARS IN SCHENECTADY', Y + 270, 44); carve('1886 – 1986', Y + 360, 52);
  x.restore();
  x.fillStyle = '#1f2a17'; x.fillRect(0, Y + h - 10, W, H - Y - h + 10); const R = rnd(3); x.strokeStyle = '#2f4022'; x.lineWidth = 2;
  for (let i = 0; i < 300; i++) { const gx = R() * W, gy = Y + h - 6 + R() * 30; hair(gx, gy, gx + (R() - .5) * 8, gy - 10 - R() * 16, '#2f4022', 2); }
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}
function sSplit(t, s) {   // 2024: one company card cracks into three
  const l = t - s.t0; ground(); const k = eio(seg(l, s.split ?? 1.6, (s.split ?? 1.6) + 1.2)), W3 = 520, gap = lerp(0, 60, k), Y = 360, h = 300;
  const parts = [['GE HEALTHCARE', 'JANUARY 2023'], ['GE AEROSPACE', 'APRIL 2024'], ['GE VERNOVA', 'APRIL 2024']], X0 = W / 2 - (3 * W3 + 2 * gap) / 2;
  parts.forEach((p, i) => { const X = X0 + i * (W3 + gap), dy = k * (i === 2 ? -20 : 30) * (i === 1 ? 1 : 1);
    x.save(); x.translate(0, dy); x.shadowColor = 'rgba(0,0,0,.6)'; x.shadowBlur = 30; paperCard(X, Y, W3, h, t); x.shadowBlur = 0;
    if (k < .5) { if (i === 1) txt('GENERAL ELECTRIC', W / 2, Y + 170, { s: 96, w: 700, al: 'center', c: C.ink, a: 1 - k * 2, id: 'ge' }); }
    else { txt(p[0], X + W3 / 2, Y + 150, { s: 54, w: 700, al: 'center', c: C.ink, a: (k - .5) * 2, id: 'sp' + i }); txt(p[1], X + W3 / 2, Y + 210, { s: 22, f: 'Mono', w: 600, ls: 3, al: 'center', c: C.red, a: (k - .5) * 2, id: 'sd' + i }); }
    if (k > 0 && k < 1) { x.strokeStyle = 'rgba(40,30,20,.5)'; x.lineWidth = 2; }
    x.restore(); });
  const kp = seg(l, (s.split ?? 1.6) + 1.8, (s.split ?? 1.6) + 2.3); if (kp > 0) { const px = X0 + 2 * (W3 + gap) + W3 / 2, py = Y + h + 40;
    x.save(); x.globalAlpha = kp; x.fillStyle = C.red; x.beginPath(); x.arc(px, py, 12, 0, 7); x.fill(); hair(px, py, px, Y + h - 20, C.red, 3);
    txt('THE SCHENECTADY WORKS', px, py + 60, { s: 26, f: 'Mono', w: 600, ls: 3, al: 'center', c: C.cream, id: 'sw' }); x.restore(); }
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}
const JOBS = [[1890, 3000], [1900, 10000], [1910, 16400], [1920, 21225], [1930, 25000], [1931, 12000], [1940, 22000], [1950, 32400], [1960, 25000], [1970, 22000], [1980, 24000], [1986, 15000], [2024, 2000]];
const POP = [[1900, 31682], [1910, 72826], [1920, 88723], [1930, 95692], [1940, 87549], [1950, 91785], [1960, 81070], [1970, 77958], [1980, 67972], [1990, 65566], [2000, 61821], [2010, 66135], [2020, 67047], [2023, 68544]];
function sChart(t, s) {   // a line of bulbs across the years; drawn up to s.to; points labelled
  const l = t - s.t0, D = s.series === 'pop' ? POP : JOBS, y0 = s.y0 ?? 1886, y1 = s.y1 ?? 2026, vmax = s.vmax ?? 35000;
  nightSky('#0d0c0c', '#17120e'); const X = 200, Y = 200, w = 1520, h = 620, px = yr => X + (yr - y0) / (y1 - y0) * w, py = v => Y + h - v / vmax * h;
  hair(X, Y + h, X + w, Y + h, C.line, 2); for (let yr = Math.ceil(y0 / 20) * 20; yr <= y1; yr += 20) { hair(px(yr), Y + h, px(yr), Y + h + 10, C.line, 2); txt(String(yr), px(yr), Y + h + 44, { s: 22, f: 'Mono', w: 600, al: 'center', c: C.dim }); }
  const prog = lerp(s.from ?? y0, s.to ?? y1, eio(seg(l, .4, (s.draw ?? 3.5) + .4)));
  const pts = D.filter(p => p[0] <= prog); if (pts.length < D.length) { const nx = D[pts.length]; if (pts.length && nx) { const a = pts[pts.length - 1], f = (prog - a[0]) / (nx[0] - a[0]); pts.push([prog, lerp(a[1], nx[1], f)]); } }
  x.save(); x.strokeStyle = 'rgba(255,196,110,.35)'; x.lineWidth = 3; x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(px(p[0]), py(p[1])) : x.moveTo(px(p[0]), py(p[1]))); x.stroke(); x.restore();
  for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], n = Math.max(1, Math.round(Math.hypot(px(b[0]) - px(a[0]), py(b[1]) - py(a[1])) / 14));
    for (let j = 0; j < n; j++) { const f = j / n, bx = lerp(px(a[0]), px(b[0]), f), by = lerp(py(a[1]), py(b[1]), f); x.fillStyle = BULB.glow + '.2)'; x.beginPath(); x.arc(bx, by, 9, 0, 7); x.fill(); x.fillStyle = BULB.warm; x.beginPath(); x.arc(bx, by, 3.4, 0, 7); x.fill(); } }
  for (const [yr, v] of D) if (yr <= prog && (s.labels || []).includes(yr)) { txt(num(v), px(yr), py(v) - 24, { s: 30, f: 'Mono', w: 600, al: 'center', c: C.cream, sh: 'rgba(0,0,0,.9)', id: 'cl' + yr });
    txt(String(yr), px(yr), py(v) - 58, { s: 20, f: 'Mono', w: 600, al: 'center', c: C.red, id: 'cy' + yr }); }
  txt(s.title || '', X, Y - 50, { s: 30, f: 'Mono', w: 600, ls: 4, c: C.cream, id: 'ct' }); srcTag(s.tag, 60, 1040, .8); items(t, s, s.items);
}
