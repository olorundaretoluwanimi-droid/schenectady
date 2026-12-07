#!/usr/bin/env python3
"""Score, foley and narration for "What Happened to Schenectady? The City GE Built" → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json. Original score, 72 BPM, D major / B minor, one score at a time:
  cold open — a low electrical hum (the sign) + piano; a harp sweep as the sign lights; stops dead at the title cut
  1886–1928 — rising: piano, strings, clarinet with the tune (D–F#–A rising, like a sign lighting letter by letter)
  1931      — piano alone in B minor, sparse
  1950      — the fullest: strings and horn state the tune
  1952      — a mechanical figure, a player piano's repeated sixteenths, quiet and uneasy (B minor)
  1969–1986 — low strings and piano, minor; one held cello note under the quote cards
  2024      — sparse piano
  2026      — the hum returns; strings and horn restate the tune in D major; piano under the credits
Signature: on each YEAR CARD a bulb switches on (relay click + 60 Hz hum swell) and a celesta note whose pitch follows
the number of people under the sign. Series foley: soft shutter on photo cut-ins, paper for cards, thump for stamps."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit, brown
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json')))
N = int(DUR * SR); S.seed(9); np.random.seed(9)
BPM = 72; BEAT = 60 / BPM; BAR = 4 * BEAT
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'D': ('D2', ['A3', 'D4', 'F#4']), 'Bm': ('B1', ['B3', 'D4', 'F#4']), 'G': ('G1', ['B3', 'D4', 'G4']), 'A': ('A1', ['A3', 'C#4', 'E4']),
      'Em': ('E2', ['B3', 'E4', 'G4']), 'F#m': ('F#1', ['A3', 'C#4', 'F#4'])}
TUNE = [(0, 'A3', 1), (1, 'D4', 1), (2, 'F#4', 1), (3, 'A4', 2), (5, 'G4', 1), (6, 'F#4', 1), (7, 'E4', 1), (8, 'D4', 4)]
def bars_in(a, b):
    t, i = a, 0
    while t < b - .5: yield t, i; t += BAR; i += 1
def low(bb): return oc(bb, 1) if bb[-1] == '1' else bb
def tune(t0, inst, v=.42, g=.16, pan=0, tr=0):
    for b_, p, n in TUNE: E(t0 + b_ * BEAT, inst, oc(p, tr) if tr else p, n * BEAT * .95, v, pan, g)
title = next(s for s in SC if s['type'] == 'title'); endcard = next(s for s in SC if s['type'] == 'end')
cards = [s for s in SC if s['type'] == 'sign' and s.get('year')]
ORDER = ['y1886', 'y1926', 'y1928', 'y1931', 'y1950', 'y1952', 'y1969', 'y1986', 'y2024', 'y2026']
spans = [('hook', 0.0, title['t0'])] + [(ORDER[i], s['t0'], cards[i + 1]['t0'] if i + 1 < len(cards) else next(x for x in SC if x.get('line') == 'z01')['t0']) for i, s in enumerate(cards)]
spans.append(('end', next(x for x in SC if x.get('line') == 'z01')['t0'], DUR))
quiet = [(q['t0'] - .3, q['t1'] + .2) for q in SC if q['type'] == 'card']
def inq(t): return any(q0 - .5 < t + BAR and t < q1 for q0, q1 in quiet)
NOTES = ['C5', 'D5', 'E5', 'F#5', 'G5', 'A5', 'B5', 'C#6', 'D6']
for name, a, b in spans:
    m0 = a + 2.8 if name != 'hook' else VO['h01']['t'] + .2
    if name.startswith('y'):
        sc = cards[ORDER.index(name)]; idx = int(round(sc['n'] / 32400 * (len(NOTES) - 1)))
        E(a + .55, 'glockenspiel', NOTES[idx], 3, .4, 0, .12)
    if name == 'hook':
        for t, i in bars_in(m0, title['t0'] - .8):
            ch = ['D', 'Bm', 'G', 'A'][i % 4]; bb, cc = CH[ch]
            E(t, 'piano', low(bb)[:-1] + '2' if not bb.endswith('1') else bb, BAR * 1.1, .26, 0, .1)
            for k, p in enumerate(cc): E(t + BEAT * (1 + k), 'piano', p, BEAT * 1.6, .2, .15, .07)
            if i >= 2: E(t, 'violas', cc[0], BAR + .3, .2, -.1, .05, attack=1.0)
        for k, p in enumerate(['D3', 'F#3', 'A3', 'D4', 'F#4', 'A4', 'D5']): E(VO['h01']['t'] + 1.4 + k * .3, 'harp', p, 2.5, .34, -.3 + k * .1, .1)
        tune(VO['h04']['t'], 'clarinet', v=.4, g=.14)
    elif name in ('y1886', 'y1926', 'y1928', 'y1950', 'y2026'):
        fullr = name in ('y1950', 'y2026')
        for t, i in bars_in(m0, b - .6):
            if inq(t): continue
            ch = ['D', 'G', 'Bm', 'A'][i % 4]; bb, cc = CH[ch]
            E(t, 'contrabass', low(bb), BAR + .2, .3, 0, .1, attack=.6)
            for k in range(4): E(t + k * BEAT, 'piano', cc[k % 3] if k != 3 else cc[1], BEAT * 1.3, .2, -.1 + .07 * k, .07)
            E(t, 'violas', cc[0], BAR + .3, .22, .1, .05, attack=1.0)
            if fullr: E(t, 'violins', oc(cc[2], 1), BAR + .3, .2, .25, .04, attack=1.2)
        tune(m0 + BAR * 2, 'horn' if fullr else 'clarinet', v=.4, g=.14 if fullr else .13, tr=-1 if fullr else 0)
        if name == 'y2026': tune(m0 + BAR * 7, 'violins', v=.36, g=.1, tr=1)
    elif name in ('y1931', 'y2024'):
        for t, i in bars_in(m0, b - .6):
            ch = ['Bm', 'G', 'Em', 'F#m'][i % 4]; bb, cc = CH[ch]
            E(t, 'piano', low(bb)[:-1] + '2' if not bb.endswith('1') else bb, BAR * 1.2, .22, 0, .08)
            if not inq(t) and i % 2 == 0: E(t + 2 * BEAT, 'piano', cc[1], BEAT * 2, .18, .15, .06)
    elif name == 'y1952':
        for t, i in bars_in(m0, b - .6):
            ch = ['Bm', 'Bm', 'G', 'F#m'][i % 4]; bb, cc = CH[ch]
            for k in range(16): E(t + k * BEAT / 4, 'piano', [cc[0], cc[1], cc[2], cc[1]][k % 4], BEAT / 4 * .8, .16, .1, .05)
            E(t, 'cellos', low(bb), BAR + .3, .22, -.2, .06, attack=.8)
    elif name in ('y1969', 'y1986'):
        for t, i in bars_in(m0, b - .6):
            if inq(t): continue
            ch = ['Bm', 'G', 'Em', 'F#m'][i % 4]; bb, cc = CH[ch]
            E(t, 'cellos', low(bb), BAR + .3, .28, -.2, .09, attack=.9); E(t, 'contrabass', low(bb), BAR + .3, .24, 0, .07, attack=1.0)
            if i % 2 == 0: E(t + BEAT, 'piano', cc[1], BEAT * 2, .2, .2, .07)
        for q0, q1 in quiet:
            if a <= q0 < b: E(q0, 'cellos', 'B1', q1 - q0 + .4, .24, 0, .08, attack=1.0)
    elif name == 'end':
        for t, i in bars_in(m0, endcard['t0'] - .4):
            ch = ['D', 'Bm', 'G', 'A'][i % 4]; bb, cc = CH[ch]
            E(t, 'cellos', low(bb), BAR + .3, .28, -.2, .09, attack=.9); E(t, 'violas', cc[0], BAR + .3, .22, .15, .05, attack=1.0)
        te = endcard['t0'] + 1.5; tune(te, 'piano', v=.34, g=.13)
        for p in ('D2', 'A3', 'D4', 'F#4'): E(te + 12 * BEAT, 'piano', p, 7, .28, .1, .1)
bounds = [(a, b) for _, a, b in spans]
def inside(t):
    for a, b in bounds:
        if a <= t < b: return b
    return DUR
ev = [e for e in ev if e['t'] < DUR - 1]
for e in ev: bnd = inside(e['t']); e['dur'] = max(.1, min(e['dur'], bnd - e['t'] - .15))
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus = S.room(mus, size=.65, mix=.24)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (3 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
i0 = int((title['t0'] - .02) * SR); mus[i0:int((title['t0'] + 8.0) * SR)] = 0
for s in cards:
    f0, f1 = s['t0'] - 1.2, s['t0'] - .05; i0, i1 = int(f0 * SR), int(f1 * SR)
    mus[i0:i1] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, i1 - i0)))[:, None]

fx = np.zeros((N, 2), np.float32)
def bulb(d=2.2, v=1.0):   # a relay click, then a 60 Hz hum swelling as the filaments warm
    n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n)
    c = hp(noise(.03), 1200) * env_exp(.03, .005); y[:len(c)] += c * .6; y[int(.02 * SR):int(.02 * SR) + len(c)] += c[:n - int(.02 * SR)] * .3
    hum = (np.sin(2 * np.pi * 60 * t) * .5 + np.sin(2 * np.pi * 120 * t) * .35 + np.sin(2 * np.pi * 180 * t) * .12) * .03 * np.clip((t - .05) / .8, 0, 1) * np.exp(-np.maximum(0, t - 1.2) * 2.5)
    return ((y + hum) * v).astype(np.float32)
for c in CU['cues']:
    if c['k'] == 'card': y = bulb(); add(fx, y, c['t'] + .5, 1.0, -.05); add(fx, y, c['t'] + .51, 1.0, .05)
def humbed(a, b, v=.02):   # the sign's low hum under the cold open and the relight
    n = int((b - a) * SR); t = np.arange(n) / SR; y = (np.sin(2 * np.pi * 60 * t) * .5 + np.sin(2 * np.pi * 120 * t) * .3 + np.sin(2 * np.pi * 180 * t) * .1)
    y *= np.clip(t / 1.5, 0, 1) * np.clip((b - a - t) / 1.0, 0, 1) * v; return y.astype(np.float32)
hb = humbed(0.3, title['t0'] - .05); add(fx, hb, 0.3, 1.0, -.1); add(fx, hb, 0.3, 1.0, .1)
r0 = next(s for s in SC if s.get('line') == 'n09'); hb = humbed(r0['t0'], r0['t1']); add(fx, hb, r0['t0'], 1.0, -.1); add(fx, hb, r0['t0'], 1.0, .1)
W_, wsr = sf.read(os.path.join(D, '../title-sequence/audio/whistle.wav')); W_ = soxr.resample(W_, wsr, SR) if wsr != SR else W_
W_ = W_.astype(np.float32) if W_.ndim == 2 else np.repeat(W_[:, None], 2, 1).astype(np.float32)
add(fx, W_[:, 0], title['t0'], .38, -.1); add(fx, W_[:, 1], title['t0'], .38, .1)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
for c in CU['cues']:
    if c['k'] == 'shutter': add(fx, shutter(.5), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.7), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.25, 140), c['t'], .05, .2)
fx += np.repeat(lp(brown(DUR), 400)[:N, None] * .007, 2, axis=1).astype(np.float32)
# ── narration: every line levelled to the same loudness (RMS of its voiced part) ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
h7 = VO['h08']; i0, i1 = int(h7['t'] * SR), int((h7['t'] + h7['d'] + .2) * SR); fx[i0:i1] *= .55   # whistle under "This is Mill Town."
out = mus * 14.0 + fx * .7 + voc
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
out = np.stack([tp_limit(limit(out[:, c], .5), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 14 + fx * .7)[vm]), 1), 'music alone', round(db((mus * 14)[~vm]), 1))
