#!/usr/bin/env python3
"""lines.json + cleaned narration durations + the shot list below → film.json and audio/cues.json.
Episode 9, Schenectady: one fixed point of view, the GE sign. Each chapter opens on its year card — the sign gauge
(lit bulbs = people working under it ÷ 32,400) — and the corner gauge keeps the chapter's count on every picture.
'at' values: seconds after the line starts, or a negative fraction of the line."""
import json, os, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.environ.get('DURFILE') or os.path.join(D, 'audio/vo/dur.json')))
GAP, QGAP, TITLE, END, TAG_IN = 0.55, 1.3, 8.0, 16.0, 1.2
PRE_CARD, CARD_LEAD = 0.5, 1.0
QUIET = {'h04', 'h07', 'a09', 'b06', 'b11', 'c06', 'c08', 'd03', 'd06', 'e07', 'e08', 'f07', 'g04', 'g06', 'k09', 'm06', 'n04', 'n09', 'z01'}

def I(k, **o): return dict(k=k, **o)
def hero(img, tag, **k): return dict(type='hero', img=img, tag=tag, **k)
def full(img, tag, **k): return dict(type='hero', img=img, tag=tag, box=[0, 0, 1920, 1080], noflash=k.pop('noflash', 0), **k)
def clipS(c, tag=None, **k): return dict(type='hero', clip=c, tag=tag or FILM23, box=[0, 0, 1920, 1080], noflash=1, **k)
def pair(L_, R_, **k): return dict(type='pair', L=L_, R=R_, **k)
def typ(lines, **k): return dict(type='type', lines=lines, **k)
def cont(**k): return dict(cont=True, **k)
def tn(a, b, **k): return dict(type='thennow', a=a, b=b, **k)
def page(img, tag, **k): return dict(type='page', img=img, tag=tag, **k)
def wall(photos, tag, **k): return dict(type='wall', photos=photos, tag=tag, **k)
def ST(text, at=.3, x=1540, y=200, s=64, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=100, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
def TX(text, x, y, at=.3, s=44, **k): return I('txt', text=text, x=x, y=y, s=s, at=at, **k)
def sign(**k): return dict(type='sign', **k)
def chart(**k): return dict(type='chart', **k)

FILM23 = '"THOMAS A. EDISON AT GENERAL ELECTRIC" · SCHENECTADY, 1923 · FORD FILM COLLECTION, NATIONAL ARCHIVES (PUBLIC DOMAIN)'
JOBSRC = 'GE SCHENECTADY EMPLOYMENT · THE OLD GE, 1886–1986, APPENDIX 1 · SCHENECTADY COUNTY PUBLIC LIBRARY'
T = {
 'ge_night': 'THE GE SIGN FROM ERIE BOULEVARD, SCHENECTADY · DEC 2022 · PHOTO: TYLER A. MCNEIL (CC BY-SA 4.0)',
 'sign09': 'BUILDING 37, GE SCHENECTADY WORKS · SEPT 2009 · PHOTO: UPSTATENYER (CC BY-SA 3.0)',
 'bldg37': 'BUILDING 37, GE SCHENECTADY WORKS · JUNE 2022 · PHOTO: ANDRE CARROTFLOWER (CC BY-SA 4.0)',
 'erie07': 'ERIE BOULEVARD AND THE GE SIGN, SCHENECTADY · MARCH 2007 · PHOTO: JAYU (CC BY-SA 2.0)',
 'view1830': 'SCHENECTADY ON THE MOHAWK RIVER · ENGRAVING AFTER W. G. WALL, c. 1830 (PUBLIC DOMAIN)',
 'shops96': 'PLAN OF THE GENERAL ELECTRIC SHOPS, SCHENECTADY · 1896 · H. L. ARNOLD (PUBLIC DOMAIN)',
 'shops96a': 'THE GENERAL ELECTRIC SHOPS, SCHENECTADY · 1896 · H. L. ARNOLD (PUBLIC DOMAIN)',
 'works07': 'GENERAL ELECTRIC WORKS, SCHENECTADY · POSTCARD, 1907 (PUBLIC DOMAIN)',
 'gepc': 'GENERAL ELECTRIC, SCHENECTADY · POSTCARD, c. 1930–45 · BOSTON PUBLIC LIBRARY (PUBLIC DOMAIN)',
 'nara_a': 'THE GE WORKS, SCHENECTADY, FROM THE AIR · LT. GODDARD, 1922 · NATIONAL ARCHIVES (PUBLIC DOMAIN)',
 'steinmetz': 'CHARLES P. STEINMETZ · WHITE STUDIO, SCHENECTADY (PUBLIC DOMAIN)',
 'ed_stein': 'THOMAS EDISON AND CHARLES STEINMETZ IN THE GE LABORATORY, SCHENECTADY (PUBLIC DOMAIN)',
 'bonds17': 'GE EMPLOYEES AT THE SCHENECTADY WORKS · OCTOBER 1917 · NATIONAL ARCHIVES (PUBLIC DOMAIN)',
 'alco06': 'AMERICAN LOCOMOTIVE CO. WORKS, SCHENECTADY · POSTCARD, 1906 (PUBLIC DOMAIN)',
 'alco11': 'AMERICAN LOCOMOTIVE WORKS, SCHENECTADY · POSTCARD, 1911 (PUBLIC DOMAIN)',
 'alco20': 'AMERICAN LOCOMOTIVE WORKS, SCHENECTADY · POSTCARD, c. 1920 (PUBLIC DOMAIN)',
 'hine_alco': 'BOYS GOING TO WORK, AMERICAN LOCOMOTIVE WORKS, SCHENECTADY · LEWIS W. HINE, FEB 1910 · NATIONAL ARCHIVES',
 'slw_ad': 'SCHENECTADY LOCOMOTIVE WORKS · ADVERTISEMENT, 1870s (PUBLIC DOMAIN)',
 'wgy23': 'THE WGY PLAYERS ON THE AIR, SCHENECTADY · 1923 (PUBLIC DOMAIN)',
 'wgy25': 'WGY, SCHENECTADY · PHILADELPHIA INQUIRER, 1925 (PUBLIC DOMAIN)',
 'wgypc': 'WGY BROADCASTING STATION, SCHENECTADY · POSTCARD, c. 1938–45 (PUBLIC DOMAIN)',
 'kellogg25': 'KELLOGG AND RICE WITH THEIR NEW LOUDSPEAKER, GE SCHENECTADY · 1925 (PUBLIC DOMAIN)',
 'alex28': 'ERNST ALEXANDERSON AT HIS TELEVISION RECEIVER, SCHENECTADY · JANUARY 1928 · NEW YORK TIMES (PUBLIC DOMAIN)',
 'qm28': '"FIRST DRAMA BROADCAST BY WIRELESS TELEVISION" · NEWSPAPER PAGE, SEPT 1928 (PUBLIC DOMAIN)',
 'qm28b': '"THE QUEEN\'S MESSENGER" IN THE WGY STUDIO, SCHENECTADY · 11 SEPT 1928 (PUBLIC DOMAIN)',
 'wrgb49': 'GE\'S TELEVISION STATION WRGB, SCHENECTADY · 1949 (PUBLIC DOMAIN)',
 'turb49': 'GE TURBINE PLANT, SCHENECTADY · 1949 · GOTTSCHO-SCHLEISNER, LIBRARY OF CONGRESS (PUBLIC DOMAIN)',
 'grout54': 'GROUT PARK SCHOOL, SCHENECTADY · 1954 · GOTTSCHO-SCHLEISNER, LIBRARY OF CONGRESS (PUBLIC DOMAIN)',
 'alco66': 'AN ALCO CENTURY 415 DIESEL · PUBLICITY PHOTO, 1966 (PUBLIC DOMAIN)',
 'rs3_15': 'AN ALCO RS-3, BUILT IN SCHENECTADY IN 1953, AT MISCI, SCHENECTADY · 2015 · PHOTO: DAVID WILSON (CC BY 2.0)',
 'casino20': 'RIVERS CASINO, ON THE OLD ALCO SITE, SCHENECTADY · OCT 2020 · PHOTO: TYLER A. MCNEIL (CC BY-SA 4.0)',
 'aerial06': 'THE GE WORKS AND SCHENECTADY FROM THE AIR · JUNE 2006 · PHOTO: N. WAYNE HANSEN (CC BY 2.5)',
 'state08': 'STATE STREET, SCHENECTADY · AUG 2008 · PHOTO: DANIEL CASE (CC BY-SA 3.0)',
}
def H(img, **k): return hero(img, T[img], **k)
def F(img, **k): return full(img, T[img], **k)
CAM = lambda z0=1.0, z1=1.08, x0=960, y0=540, x1=960, y1=540, d=12: [[0, x0, y0, z0, 0], [d, x1, y1, z1, 0]]

S = {
 # ── cold open: the sign comes back on ──
 'h01': sign(full=1, sweep=[1.2, 4.2], tag='THE GE SIGN, BUILDING 37 · DRAWN FROM PHOTOGRAPHS'),
 'h02': F('ge_night', z=[1.18, 1.05], fy=.42, items=[TX('167 FEET', 1500, 760, at=-.3, s=60, f='Mono', w=600, c='#E5512F'), TX('LETTERS 10 FEET TALL', 1500, 830, at=-.55, s=34, f='Mono', w=600)]),
 'h03': F('sign09', z=[1.0, 1.08], fy=.3, items=[ST('1926 → 2026', at=.5, x=1460, y=880, s=70)]),
 'h04': chart(series='jobs', to=2024, labels=[1950, 2024], draw=4.5, title='PEOPLE WORKING UNDER THE SIGN', tag=JOBSRC),
 'h05': clipS('e_walk', items=[]),
 'h06': F('alco11', z=[1.0, 1.07]),
 'h07': F('bldg37', z=[1.0, 1.1], fy=.35),
 # ── 1886 ──
 'a02': F('view1830', z=[1.0, 1.1]),
 'a03': H('works07', box=[60, 300, 1800, 580]),
 'a04': page('shops96', T['shops96'], sc=1.05, items=[ST('ERIE CANAL', at=-.5, x=1500, y=160, s=44)]),
 'a05': cont(items=[CT(7500, 'RAISED BY LOCAL MEN', pre='$', at=-.4, x=1450, y=300, s=110)]),
 'a06': F('shops96a', z=[1.0, 1.08], items=[ST('JUNE · OCTOBER · DECEMBER 1886', at=.5, x=960, y=180, s=44), CT(300, 'WORKERS BY DECEMBER', at=-.35, x=1500, y=880, s=110)]),
 'a07': F('nara_a', z=[1.02, 1.12], fy=.6, items=[ST('1892 · GENERAL ELECTRIC', at=-.5, x=1430, y=200, s=56)]),
 'a08': pair(dict(img='ed_stein', box=[110, 140, 820, 760], tag=T['ed_stein']), dict(img='kellogg25', box=[990, 200, 820, 640], at=-.5, tag=T['kellogg25']),
             items=[CT(10000, 'AT THE WORKS IN 1900', at=-.3, x=960, y=1010, s=70)]),
 'a09': F('works07', z=[1.25, 1.4], fx=.3, items=[]),
 # ── 1926 ──
 'b02': F('nara_a', z=[1.15, 1.3], fx=.55, fy=.55, items=[TX('A CITY INSIDE THE CITY', 960, 180, at=.5, s=56, w=700, al='center')]),
 'b03': F('bonds17', z=[1.0, 1.08], fy=.55, items=[CT(21225, 'AT THE WORKS IN 1920', at=.3, x=1460, y=880, s=110)]),
 'b04': pair(dict(img='steinmetz', box=[200, 120, 640, 820], tag=T['steinmetz']), dict(img='ed_stein', box=[960, 200, 780, 640], at=-.6, tag=T['ed_stein'])),
 'b05': clipS('e_car', items=[]),
 'b06': clipS('e_tour_t', items=[]),
 'b07': F('gepc', z=[1.0, 1.1], items=[ST('MAY 1926', at=.6, x=1500, y=180, s=70)]),
 'b08': pair(dict(img='slw_ad', box=[110, 160, 840, 560], tag=T['slw_ad']), dict(img='alco06', box=[1000, 160, 820, 600], at=-.55, tag=T['alco06'])),
 'b09': H('hine_alco', box=[560, 40, 800, 1000], z=[1.0, 1.06], fy=.4),
 'b10': dict(type='slogan', img='alco20', tag='SCHENECTADY\'S MOTTO'),
 'b11': F('gepc', z=[1.1, 1.2], fy=.3),
 # ── 1928 ──
 'c02': F('wgy23', z=[1.0, 1.08], items=[ST('WGY · 1923', at=.5, x=1500, y=180, s=60)]),
 'c03': dict(type='scantv', img='alex28', bg='alex28', tag=T['alex28'], pass_=2.6, fy=.3, cap='JANUARY 1928 · THE FIRST HOME RECEIVERS'),
 'c04': cont(items=[]),
 'c05': dict(type='scantv', img='qm28b', bg='qm28b', tag=T['qm28b'], cap='11 SEPTEMBER 1928 · "THE QUEEN\'S MESSENGER"'),
 'c06': page('qm28', T['qm28'], sc=1.0, rot=1.2),
 'c07': F('wrgb49', z=[1.0, 1.1], items=[ST('EPISODE 8 · ZENITH & RCA', at=.4, x=1440, y=200, s=44)]),
 'c08': F('gepc', z=[1.05, 1.15], grade='b'),
 # ── 1931 ──
 'd02': chart(series='jobs', from_=1920, to=1931, labels=[1930, 1931], draw=3.0, title='PEOPLE WORKING UNDER THE SIGN', tag=JOBSRC),
 'd03': clipS('e_floor', grade='b', items=[]),
 'd04': clipS('e_women', items=[]),
 'd05': F('view1830', z=[1.15, 1.25], items=[CT(95692, 'PEOPLE IN THE CITY · 1930 CENSUS', at=.6, x=1420, y=880, s=110)]),
 'd06': F('nara_a', z=[1.0, 1.05], grade='b'),
 # ── 1950 ──
 'e02': F('turb49', z=[1.0, 1.1], fy=.5, items=[CT(22000, 'AT THE WORKS IN 1940', at=.3, x=1460, y=880, s=110)]),
 'e03': clipS('e_women', items=[TX('1 IN 3', 1500, 820, at=-.35, s=120, f='Mono', w=600, c='#E5512F', al='center'), TX('OF THE AREA\'S WORKERS · 1944', 1500, 880, at=-.3, s=26, f='Mono', w=600, al='center')]),
 'e04': dict(type='type', lines=['RUTLAND, VERMONT', '→ SCHENECTADY'], redLine=1, s=100, img='turb49', dim=.84, tag='SCHENECTADY COUNTY PUBLIC LIBRARY · WORLD WAR II'),
 'e05': dict(type='type', lines=['15 JANUARY 1946', 'ON STRIKE'], redLine=1, s=120, img='bonds17', dim=.86, tag='THE FIRST COMPANY-WIDE STRIKE AT GE · SCHENECTADY COUNTY PUBLIC LIBRARY'),
 'e06': F('turb49', z=[1.1, 1.25], fx=.4),
 'e07': sign(n=32400, from_=22000, year=None, label='1950 · THE MOST EVER', tag=JOBSRC),
 'e08': F('grout54', z=[1.0, 1.08]),
 # ── 1952 ──
 'f02': dict(type='type', lines=['KURT VONNEGUT', 'GE NEWS BUREAU · 1947–1951'], redLine=1, s=88, img='bldg37', dim=.86, tag='ALBANY WRITERS INSTITUTE · NO PHOTOGRAPHS: STILL UNDER COPYRIGHT'),
 'f03': clipS('e_floor'),
 'f04': dict(type='type', lines=['PLAYER PIANO', 'AUGUST 1952'], redLine=1, s=120, tag='KURT VONNEGUT, PLAYER PIANO (SCRIBNER, 1952)'),
 'f05': dict(type='ilium', swap=2.2, banks=3.6, tag='A MAP OF THE NOVEL\'S CITY · NOT TO SCALE'),
 'f06': cont(items=[]),
 'f07': clipS('e_floor', items=[]),
 # ── 1969 ──
 'g02': pair(dict(img='alco66', box=[110, 160, 840, 700], tag=T['alco66']), dict(img='rs3_15', box=[1000, 220, 820, 560], at=-.5, tag=T['rs3_15'])),
 'g03': F('alco06', z=[1.0, 1.1], items=[ST('1849 – 1969', at=-.55, x=1480, y=880, s=80)]),
 'g04': dict(type='slogan', img='alco20', dark='HAULS', darkAt=.4, tag='SCHENECTADY\'S MOTTO'),
 'g05': chart(series='pop', y0=1890, y1=2026, vmax=100000, to=1980, labels=[1930, 1980], draw=4.5, title='PEOPLE LIVING IN THE CITY OF SCHENECTADY', tag='U.S. CENSUS · CITY OF SCHENECTADY'),
 'g06': F('works07', z=[1.0, 1.1]),
 # ── 1986 ──
 'k02': chart(series='jobs', from_=1950, to=1980, labels=[1970, 1980], draw=2.5, title='PEOPLE WORKING UNDER THE SIGN', tag=JOBSRC),
 'k03': dict(type='type', lines=['1981 · JACK WELCH', 'FIX IT, SELL IT OR CLOSE IT'], redLine=0, s=84, img='sign09', dim=.86, tag='THE OLD GE, 1886–1986, CH. 1 · SCHENECTADY COUNTY PUBLIC LIBRARY'),
 'k04': F('turb49', z=[1.05, 1.15], grade='b', items=[ST('→ SOUTH CAROLINA', at=-.35, x=1420, y=200, s=64)]),
 'k05': dict(type='tomb', morph=99, tag='THE "100 YEARS" STONE, 1986 · DRAWN FROM THE OLD GE, CH. 1'),
 'k06': cont(items=[ST('17 NOV 1986', at=.3, x=1560, y=180, s=54), CT(800, 'MARCHED ON CITY HALL', at=.6, x=330, y=200, s=90), ST('− 3,000 JOBS', at=-.4, x=1560, y=930, s=60)]),
 'k07': dict(type='tomb', morph=.6, tag='THE "100 YEARS" STONE, 1986 · DRAWN FROM THE OLD GE, CH. 1'),
 'k08': chart(series='jobs', from_=1980, to=2024, labels=[1986, 2024], draw=4.0, title='PEOPLE WORKING UNDER THE SIGN', tag=JOBSRC + ' · CH. 14 (2024)'),
 'k09': F('erie07', z=[1.0, 1.08]),
 # ── 2024 ──
 'm02': F('aerial06', z=[1.0, 1.1]),
 'm03': dict(type='split', split=2.0, tag='GE HEALTHCARE: JAN 2023 · GE VERNOVA AND GE AEROSPACE: APRIL 2024'),
 'm04': cont(items=[]),
 'm05': F('bldg37', z=[1.05, 1.12], items=[ST('ZIP 12345', at=-.4, x=1460, y=880, s=96)]),
 'm06': F('sign09', z=[1.1, 1.2], fy=.2),
 # ── 2026 ──
 'n02': dict(type='type', lines=['NOVEMBER 2023', 'THE FIRST WIND TURBINE', 'BUILT AT THE WORKS · 6.1 MW'], redLine=0, s=84, img='aerial06', dim=.82, tag='THE OLD GE, CH. 14 · SCHENECTADY COUNTY PUBLIC LIBRARY'),
 'n03': F('bldg37', z=[1.0, 1.08], items=[CT(130, 'MILLION DOLLARS · SINCE 2023', pre='$', post='M', at=.4, x=1420, y=700, s=110), CT(300, 'JOBS, AND MORE', pre='', post='+', at=-.5, x=1420, y=900, s=90)]),
 'n04': F('erie07', z=[1.05, 1.12]),
 'n05': F('casino20', z=[1.0, 1.08], items=[ST('8 FEB 2017', at=-.4, x=1500, y=200, s=56)]),
 'n06': chart(series='pop', y0=1890, y1=2026, vmax=100000, from_=1980, to=2023, labels=[1930, 2000, 2023], draw=4.0, title='PEOPLE LIVING IN THE CITY OF SCHENECTADY', tag='U.S. CENSUS (2023: ESTIMATE)'),
 'n07': F('sign09', z=[1.0, 1.06], grade='b'),
 'n08': F('bldg37', z=[1.1, 1.2], fx=.6),
 'n09': sign(full=1, sweep=[.6, 3.6], tag='THE GE SIGN, BUILDING 37 · DRAWN FROM PHOTOGRAPHS'),
 # ── sign-off ──
 'z01': F('ge_night', z=[1.05, 1.15], fy=.42),
 'z02': clipS('e_walk', items=[]),
 'z03': F('erie07', z=[1.0, 1.06]),
}
# quote cards: a dim picture behind
QBG = {'q01': dict(clip='e_women'), 'q02': dict(img='erie07')}
# chapter cards: year, title, workforce (from → to), the count's label
YEARS = {'y1886': dict(year=1886, title='Two empty buildings', n=300, from_=0, label='WORKERS · DECEMBER 1886'),
         'y1926': dict(year=1926, title='The sign goes up', n=21225, from_=300, label='AT THE WORKS · 1920'),
         'y1928': dict(year=1928, title='Television, from here', n=25000, from_=21225, label='AT THE WORKS · 1930'),
         'y1931': dict(year=1931, title='The bottom', n=12000, from_=25000, label='AT THE WORKS · 1931'),
         'y1950': dict(year=1950, title='32,400', n=32400, from_=12000, label='AT THE WORKS · 1950'),
         'y1952': dict(year=1952, title='Ilium', n=32400, from_=32400, label='AT THE WORKS · 1950'),
         'y1969': dict(year=1969, title='The locomotives stop', n=22000, from_=32400, label='AT THE WORKS · 1970'),
         'y1986': dict(year=1986, title='A hundred years, a tombstone', n=15000, from_=22000, label='AT THE WORKS · 1986'),
         'y2024': dict(year=2024, title='Three companies', n=2000, from_=15000, label='AT THE WORKS · 2024, ABOUT'),
         'y2026': dict(year=2026, title='Back on', n=2000, from_=2000, label='AT THE WORKS · ABOUT')}
CNT = {'hook': None, 'end': None, **{k: v['n'] for k, v in YEARS.items()}}
CNT['y1952'] = 32400

def fix(d):   # from_/pass_ → from/pass (Python keywords)
    if isinstance(d, dict):
        for a, b in (('from_', 'from'), ('pass_', 'pass')):
            if a in d: d[b] = d.pop(a)
        for v in d.values(): fix(v)
    elif isinstance(d, list):
        for v in d: fix(v)
    return d
fix(S); fix(YEARS)

scenes, subs, voice, cues = [], [], [], []
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(vt - t0 + (v if v >= 0 else -v * d), 3)
t = 0.6; prev_ch = None; title_t = None; cnt = None
for l in L:
    lid, ch = l['id'], l['chapter']
    if ch != prev_ch: cnt = CNT.get(ch)
    if l.get('card'):
        c = l['card']; sc = dict(type='card', q=c['q'], who=c['who'], role=c['role'], src=c['src'], **QBG.get(lid, {}))
        add(sc, t); cues.append(dict(k='paper', t=round(t, 3))); t += c['hold'] + .9; prev_ch = ch; continue
    d = DUR[lid]
    if ch != prev_ch and ch in YEARS:   # a new chapter: the year card carries the chapter's first line (the year)
        t += PRE_CARD; y = YEARS[ch]
        add(dict(type='sign', year=y['year'], title=y['title'], n=y['n'], **{'from': y['from']}, label=y['label'], cnt=cnt, line=lid, tag=JOBSRC), t)
        cues.append(dict(k='card', t=round(t, 3)))
        vt = t + CARD_LEAD; voice.append(dict(id=lid, t=round(vt, 3), d=d))   # the year is on the card: no caption
        t = max(vt + d + .8, t + 3.8); prev_ch = ch; continue
    prev_ch = ch; vt = t
    if lid == 'h08':   # "This is Mill Town." — the title clip starts TAG_IN s before the line, as the logo appears
        t0 = round((vt + .2) * 30) / 30; title_t = t0; vt = t0 + TAG_IN; add(dict(type='title'), t0)
        voice.append(dict(id=lid, t=round(vt, 3), d=d)); cues.append(dict(k='title', t=t0))
        t = t0 + TITLE + .3; continue
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    if sh.get('cont'):
        last = scenes[-1]
        for it in sh.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
    else:
        sc = copy.deepcopy(sh); sc['line'] = lid; sc['vd'] = d; sc['cnt'] = cnt
        add(sc, max(0.0, vt - .25))
    voice.append(dict(id=lid, t=round(vt, 3), d=d))
    tot = sum(len(s) for s in l['subs']); a = vt
    for s in l['subs']:
        b = a + d * len(s) / tot; subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=s)); a = b
    t = vt + d + (QGAP if lid in QUIET else GAP)
end = add(dict(type='end', img='ge_night'), t + .4); DURT = round(t + .4 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
CREDITS = ['What Happened to Schenectady? The City GE Built',
           'FILM · "THOMAS A. EDISON AT GENERAL ELECTRIC" (1923) · FORD FILM COLLECTION, NATIONAL ARCHIVES',
           'PHOTOGRAPHS · NATIONAL ARCHIVES · LIBRARY OF CONGRESS (GOTTSCHO-SCHLEISNER, LEWIS W. HINE) · BOSTON PUBLIC LIBRARY',
           'TYLER A. McNEIL · ANDRE CARROTFLOWER · UPSTATENYER · JAYU · N. WAYNE HANSEN · DANIEL CASE · DAVID WILSON',
           '(CC BY / CC BY-SA / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'HISTORY AND FIGURES · GEORGE WISE, THE OLD GE, 1886–1986 · SCHENECTADY COUNTY PUBLIC LIBRARY',
           'U.S. CENSUS · GE VERNOVA · EMPIRE STATE DEVELOPMENT · DAILY GAZETTE · TIMES UNION',
           'MUSIC · ORIGINAL SCORE']
film = dict(dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'pair', 'wall', 'page') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line'), cnt=s.get('cnt')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, title at {title_t} (frame {round(title_t * 30)})')
for s in scenes:
    if s['type'] == 'sign' and s.get('year'): print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['year']} · {s['title']}")
