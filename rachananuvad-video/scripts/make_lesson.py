#!/usr/bin/env python3
"""रचनानुवादकौमुदी पाठ-वीडियो (संस्कृत दर्शन) — एक ही, स्थिर रूप।

उपयोग:
  python3 make_lesson.py check  lesson.json                  # पाठ-फ़ाइल की जाँच + बोर्ड का पूरा पाठ छापे
  python3 make_lesson.py script lesson.json                  # ElevenLabs में डालने वाला पाठ (क्रमांक-रहित, ठहराव-सहित)
  python3 make_lesson.py stills lesson.json audio.mp3 [--line-audio N=file.mp3 ...] [--allow-guess] 10 45.5
  python3 make_lesson.py render lesson.json audio.mp3 [--line-audio N=file.mp3 ...] [--main-has-all] [--allow-guess] [--out file.mp4]

रूप-रेखा (बदलें नहीं): 1280x720, 30fps; ऊपर पट्टी — बाएँ "संस्कृत दर्शन / SANSKRIT DARSHAN",
बीच में बड़ा "रचनानुवादकौमुदी" + "अभ्यास N"; बाएँ कार्टून अध्यापक (कुर्ता-बण्डी, चश्मा, तिलक, छड़ी, पुस्तक);
दाएँ हरा बोर्ड, चॉक-लिखावट बोलने के साथ-साथ; नीचे हिन्दी सबटाइटल।
"""
import os, sys, json, math, re, subprocess, wave, argparse
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, '..', 'assets', 'fonts') + '/'
W, H, FPS = 1280, 720, 30
HB, CAP_H = 92, 78
BX0, BY0, BX1, BY1 = 400, 118, 1258, 626
FLOOR = 612
SR = 44100
GAP, PAGE_GAP = 0.55, 0.95            # gaps in the finished video
LINE_BREAK = 0.9                       # a pause this long in the recording = new line
COL = {'WH': (245, 245, 238, 255), 'YE': (250, 226, 140, 255), 'PK': (255, 186, 200, 255),
       'BL': (175, 215, 255, 255), 'GR': (190, 240, 190, 255)}
DEV = str.maketrans('0123456789', '०१२३४५६७८९')

# ---------------- text ----------------
def _font(name, size): return ImageFont.truetype(FD + name, size, layout_engine=ImageFont.Layout.RAQM)
def _is_dev(ch): return '\u0900' <= ch <= '\u097F' or ch in '\u200c\u200d'
def _runs(text):
    out = []
    for ch in text:
        k = _is_dev(ch) or (ch == ' ' and out and out[-1][0])
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return out
_fc = {}
def text_img(text, family, size, color, bold=False, chalk=False, ycrop=True):
    wt = '700' if bold else '400'; key = (family, size, wt)
    if key not in _fc:
        if family == 'kalam': _fc[key] = (_font(f'kalam-devanagari-{wt}-normal.woff', size), _font(f'kalam-latin-{wt}-normal.woff', size))
        else: _fc[key] = (_font(f'noto-sans-devanagari-devanagari-{wt}-normal.woff', size), _font(f'noto-sans-devanagari-latin-{wt}-normal.woff', size))
    fd, fl = _fc[key]; parts = []
    for k, t in _runs(text):
        f = fd if k else fl
        if not k and ' ' in t:
            for i, wd in enumerate(t.split(' ')):
                if i: parts.append((None, int(size * 0.3)))
                if wd: parts.append((wd, f))
        else: parts.append((t, f))
    widths = [p[1] if p[0] is None else int(math.ceil(p[1].getlength(p[0]))) for p in parts]
    im = Image.new('RGBA', (sum(widths) + 10, int(size * 1.9)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 5
    for (t, f), wd in zip(parts, widths):
        if t is not None: d.text((x, int(size * 0.25)), t, font=f, fill=color)
        x += wd
    a = np.array(im); ys, xs = np.where(a[..., 3] > 10)
    a = a[max(0, ys.min() - 4):ys.max() + 5, max(0, xs.min() - 3):xs.max() + 4] if ycrop else a[:, max(0, xs.min() - 3):xs.max() + 4]
    if chalk:
        rng = np.random.default_rng(sum(map(ord, text)) % 2**32)
        n = rng.random(a.shape[:2]); a[..., 3] = (a[..., 3] * np.where(n < 0.2, 0.5, 1.0)).astype(np.uint8)
    return a[..., [2, 1, 0, 3]]

def blend(dst, img, x, y, frac=1.0, alpha=1.0):
    h, w = img.shape[:2]; cw = int(w * frac)
    if cw <= 0: return
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + cw), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return
    sub = img[y0 - y:y1 - y, x0 - x:x1 - x]; a = sub[..., 3:4].astype(np.float32) / 255 * alpha
    dst[y0:y1, x0:x1] = (dst[y0:y1, x0:x1].astype(np.float32) * (1 - a) + sub[..., :3] * a).astype(np.uint8)

def ak(s): return max(1, len(re.findall(r'[\u0905-\u0914]|[\u0915-\u0939](?!\u094d)', s)))

# ---------------- lesson file ----------------
def load_lesson(p):
    L = json.load(open(p, encoding='utf-8'))
    errs = []
    nums = [l['n'] for l in L['lines']]
    if nums != list(range(1, len(nums) + 1)): errs.append('lines के n 1 से क्रम में नहीं हैं')
    for l in L['lines']:
        if not l['phrases'] or any(not x.strip() for x in l['phrases']): errs.append(f'पंक्ति {l["n"]}: खाली phrase')
        if re.match(r'^\s*[0-9०-९]+[.)]', ' '.join(l['phrases'])): errs.append(f'पंक्ति {l["n"]}: पंक्ति क्रमांक से शुरू है — हटाएँ')
    for r in L['board']:
        for s in r['segments']:
            if s['color'] not in COL: errs.append(f'रंग गलत: {s["color"]}')
            if not 1 <= s['line'] <= len(L['lines']): errs.append(f'बोर्ड "{s["text"]}": line गलत'); continue
            n = len(L['lines'][s['line'] - 1]['phrases'])
            if not (1 <= s['phrases'][0] <= s['phrases'][1] <= n): errs.append(f'बोर्ड "{s["text"]}": phrases {s["phrases"]} गलत (पंक्ति {s["line"]} में {n} phrase)')
    pages = sorted({r['page'] for r in L['board']})
    if pages != list(range(len(pages))): errs.append('बोर्ड पन्ने 0 से क्रम में नहीं')
    breaks = sum(1 for l in L['lines'] if l.get('page_break_before'))
    if breaks != len(pages) - 1: errs.append(f'page_break_before {breaks} हैं, बोर्ड पन्ने {len(pages)} — मेल नहीं')
    return L, errs

def cmd_check(p):
    L, errs = load_lesson(p)
    print(f'अभ्यास {L["abhyas"]} — पुस्तक पृष्ठ {L.get("book_pages","?")} — {len(L["lines"])} पंक्तियाँ, {len(L["board"])} बोर्ड-पंक्तियाँ')
    for e in errs: print('त्रुटि:', e)
    print('\n— बोर्ड पर लिखा जाने वाला पाठ —')
    pg = -1
    for r in L['board']:
        if r['page'] != pg: pg = r['page']; print(f'\n[पन्ना {pg + 1}]')
        print('  ' + ''.join(s['text'] for s in r['segments']))
    for n in L.get('notes', []): print('⚠', n)
    return 1 if errs else 0

def cmd_script(p):
    L, errs = load_lesson(p)
    if errs: print('\n'.join('त्रुटि: ' + e for e in errs)); return 1
    out = ' <break time="1.5s" /> '.join(' '.join(l['phrases']) for l in L['lines'])
    print(out); return 0

# ---------------- audio → lines → phrases ----------------
def load_wav(path):
    tmp = '/tmp/_ml_%d.wav' % (abs(hash(path)) % 10**8)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-ac', '1', '-ar', str(SR), tmp], check=True)
    with wave.open(tmp) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    return x, tmp

def speech_pieces(wavpath, dur):
    err = subprocess.run(['ffmpeg', '-i', wavpath, '-af', 'silencedetect=noise=-40dB:d=0.18', '-f', 'null', '-'], capture_output=True, text=True).stderr
    ss = [float(v) for v in re.findall(r'silence_start: ([\d.]+)', err)]; se = [float(v) for v in re.findall(r'silence_end: ([\d.]+)', err)]
    se += [dur] * (len(ss) - len(se))
    out, t = [], 0.0
    for a, b in zip(ss, se):
        if a > t + 0.08: out.append([t, a])
        t = b
    if dur > t + 0.08: out.append([t, dur])
    return out

def group_lines(pieces, n_lines, allow_guess, phrase_counts):
    groups = [[pieces[0]]]
    for p in pieces[1:]:
        if p[0] - groups[-1][-1][1] >= LINE_BREAK: groups.append([p])
        else: groups[-1].append(p)
    if len(groups) == n_lines: return groups, False
    if not allow_guess:
        sys.exit(f'रुकें: रिकॉर्डिंग में {len(groups)} पंक्तियाँ मिलीं, पाठ में {n_lines} हैं। '
                 'ElevenLabs में script वाला पाठ ही (हर पंक्ति के बाद <break time="1.5s" />) डालकर दोबारा बनाएँ, '
                 'या --allow-guess से अनुमान-आधारित मिलान करें (फिर वीडियो ध्यान से जाँचें)।')
    # fallback: duration DP over all pieces
    import functools
    sys.setrecursionlimit(100000)
    dur = [b - a for a, b in pieces]; gaps = [pieces[i + 1][0] - pieces[i][1] for i in range(len(pieces) - 1)] + [2.0]
    E = phrase_counts; r = sum(dur) / sum(E); n = len(pieces)
    @functools.lru_cache(None)
    def f(i, j):
        if j == len(E): return (0.0, ()) if i == n else (1e9, ())
        best = (1e9, ())
        for k in range(i + 1, n + 1):
            D = sum(dur[i:k]); e = E[j] * r
            if D > 3 * e + 3: break
            c = (D - e) ** 2 / e - 4.0 * gaps[k - 1]; rr = f(k, j + 1)
            if c + rr[0] < best[0]: best = (c + rr[0], ((i, k),) + rr[1])
        return best
    _, seg = f(0, 0)
    return [pieces[i:k] for i, k in seg], True

def phrase_times(group, phrases):
    """(start,end) of every phrase inside one line's recording."""
    if len(group) == len(phrases): return [tuple(p) for p in group], True
    a, b = group[0][0], group[-1][1]
    w = [ak(p) for p in phrases]; tot = sum(w); out = []; t = a
    for x in w:
        d = (b - a) * x / tot; out.append((t, t + d)); t += d
    return out, False

def build(L, audio, line_audio, allow_guess, main_has_all=False):
    X, xw = load_wav(audio)
    own = {int(k): v for k, v in line_audio.items()}
    # main_has_all: मुख्य रिकॉर्डिंग में सब पंक्तियाँ हैं; --line-audio वाली पंक्तियों का पुराना अंश छोड़ा जाता है
    need = [l for l in L['lines'] if main_has_all or l['n'] not in own]
    pcs = speech_pieces(xw, len(X) / SR)
    groups, guessed = group_lines(pcs, len(need), allow_guess, [sum(ak(p) for p in l['phrases']) for l in need])
    src = {}
    for l, g in zip(need, groups): src[l['n']] = (X, g)
    for n, path in own.items():
        Y, yw = load_wav(path); src[n] = (Y, speech_pieces(yw, len(Y) / SR))
    report = []
    t = 1.0; out = [np.zeros(int(SR * 1.0), np.float32)]; plan = []; ptime = {}; page_start = {0: 0.0}
    for l in L['lines']:
        n = l['n']
        if l.get('page_break_before'):
            out.append(np.zeros(int(SR * PAGE_GAP), np.float32)); page_start[len(page_start)] = t + 0.05; t += PAGE_GAP
        Y, g = src[n]
        a = max(0, g[0][0] - 0.05); b = g[-1][1] + 0.10; seg = Y[int(a * SR):int(b * SR)]
        # match loudness of separately supplied clips to the main recording
        if n in own:
            m_ref = np.sqrt(np.mean(X ** 2)) + 1e-9; m = np.sqrt(np.mean(seg ** 2)) + 1e-9; seg = seg * min(2.0, m_ref / m * 0.95)
        off = t - a
        pts, exact = phrase_times([[p[0], p[1]] for p in g], l['phrases'])
        if not exact: report.append(n)
        for k, (pa, pb) in enumerate(pts, 1): ptime[(n, k)] = (pa + off, pb + off)
        plan.append(dict(n=n, s=t + 0.05, e=t + len(seg) / SR - 0.1, cap=' '.join(l['phrases'])))
        out.append(seg); t += len(seg) / SR
        out.append(np.zeros(int(SR * GAP), np.float32)); t += GAP
    out.append(np.zeros(int(SR * 1.2), np.float32)); total = t + 1.2
    aud = np.concatenate(out)
    return dict(aud=aud, plan=plan, ptime=ptime, page_start=page_start, total=total, guessed=guessed, approx_lines=report)

# ---------------- drawing ----------------
def background(abhyas):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, HB, 0, H); g.add_color_stop_rgb(0, .93, .87, .76); g.add_color_stop_rgb(1, .84, .76, .64); c.set_source(g); c.paint()
    c.set_source_rgb(.55, .40, .28); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()
    c.set_source_rgb(.47, .33, .22); c.rectangle(0, FLOOR - 4, W, 7); c.fill()
    for xx in range(0, W, 160): c.set_source_rgba(0, 0, 0, .07); c.rectangle(xx, FLOOR + 3, 2, H - FLOOR); c.fill()
    c.set_source_rgb(.45, .29, .16); c.rectangle(BX0 - 14, BY0 - 14, BX1 - BX0 + 28, BY1 - BY0 + 28); c.fill()
    g = cairo.RadialGradient((BX0 + BX1) / 2, (BY0 + BY1) / 2, 60, (BX0 + BX1) / 2, (BY0 + BY1) / 2, 620)
    g.add_color_stop_rgb(0, .20, .36, .27); g.add_color_stop_rgb(1, .14, .27, .20); c.set_source(g); c.rectangle(BX0, BY0, BX1 - BX0, BY1 - BY0); c.fill()
    rng = np.random.default_rng(3)
    for _ in range(14):
        x, y, r = rng.uniform(BX0 + 20, BX1 - 20), rng.uniform(BY0 + 20, BY1 - 20), rng.uniform(20, 70)
        g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 1, 1, 1, .045); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    g = cairo.RadialGradient(205, FLOOR + 14, 5, 205, FLOOR + 14, 120); g.add_color_stop_rgba(0, 0, 0, 0, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.save(); c.translate(205, FLOOR + 14); c.scale(1, .18); c.translate(-205, -(FLOOR + 14)); c.set_source(g); c.arc(205, FLOOR + 14, 120, 0, 2 * math.pi); c.fill(); c.restore()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy()
    cv2.rectangle(a, (1150, BY1 + 4), (1180, BY1 + 10), (240, 245, 245), -1); cv2.rectangle(a, (1190, BY1 + 4), (1212, BY1 + 10), (140, 215, 250), -1)
    hdr = a[:HB]; gx = np.linspace(0, 1, W)[None, :, None]
    hdr[:] = (np.array([60, 25, 105]) * (1 - gx) + np.array([30, 20, 70]) * gx).astype(np.uint8); hdr[HB - 5:] = (60, 170, 225)
    cw = 300; hdr[:HB - 5, :cw] = (95, 55, 25); hdr[:HB - 5, cw:cw + 4] = (60, 170, 225)
    c1 = text_img('संस्कृत दर्शन', 'noto', 34, (255, 255, 255, 255), bold=True); blend(a, c1, (cw - c1.shape[1]) // 2, 8)
    c2 = text_img('SANSKRIT DARSHAN', 'noto', 19, (150, 220, 255, 255), bold=True); blend(a, c2, (cw - c2.shape[1]) // 2, 56)
    t1 = text_img('रचनानुवादकौमुदी', 'noto', 44, (170, 236, 255, 255), bold=True)
    t2 = text_img('अभ्यास ' + str(abhyas).translate(DEV), 'noto', 30, (255, 255, 255, 255), bold=True)
    tw = t1.shape[1] + 36 + t2.shape[1]; x = cw + 4 + (W - cw - 4 - tw) // 2; ty = (HB - 5 - t1.shape[0]) // 2
    blend(a, t1, x, ty); blend(a, t2, x + t1.shape[1] + 36, ty + t1.shape[0] - t2.shape[0] - 6)
    return a

TX0, TY0, TW_, TH_ = 0, 150, 640, 480
def _rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()
def _ell(c, cx, cy, rx, ry): c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def _fs(c, fill, line=(.18, .12, .08), lw=2.2): c.set_source_rgb(*fill); c.fill_preserve(); c.set_source_rgb(*line); c.set_line_width(lw); c.stroke()
def teacher(mouth, blink, point, tip, sway):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, TW_, TH_); c = cairo.Context(s); c.translate(-TX0, -TY0)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    skin, skin_d = (.86, .65, .49), (.76, .54, .39); kurta, kurta_d = (.97, .95, .89), (.86, .83, .76); vest, vest_d = (.50, .14, .15), (.40, .10, .11)
    ox = 205
    for x0 in (-38, 8):
        c.move_to(ox + x0, 500); c.line_to(ox + x0 - 2, FLOOR - 6); c.line_to(ox + x0 + 30, FLOOR - 6); c.line_to(ox + x0 + 32, 500); c.close_path(); _fs(c, (.93, .91, .86))
    for x0 in (-42, 6): _rr(c, ox + x0 - 8, FLOOR - 14, 52, 16, 7); _fs(c, (.30, .19, .11))
    c.move_to(ox - 62, 318); c.curve_to(ox - 74, 380, ox - 76, 480, ox - 72, 530); c.line_to(ox + 72, 530)
    c.curve_to(ox + 76, 480, ox + 74, 380, ox + 62, 318); c.curve_to(ox + 30, 300, ox - 30, 300, ox - 62, 318); c.close_path()
    g = cairo.LinearGradient(ox - 70, 0, ox + 70, 0); g.add_color_stop_rgb(0, *kurta_d); g.add_color_stop_rgb(.45, *kurta); g.add_color_stop_rgb(1, *kurta_d)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(.45, .40, .33); c.set_line_width(2); c.stroke()
    for side in (-1, 1):
        c.move_to(ox + side * 8, 312); c.line_to(ox + side * 56, 322); c.curve_to(ox + side * 62, 380, ox + side * 60, 430, ox + side * 58, 458); c.line_to(ox + side * 6, 458); c.close_path()
        g = cairo.LinearGradient(ox + side * 60, 0, ox, 0); g.add_color_stop_rgb(0, *vest_d); g.add_color_stop_rgb(1, *vest)
        c.set_source(g); c.fill_preserve(); c.set_source_rgb(*vest_d); c.set_line_width(2); c.stroke()
    c.set_source_rgb(.86, .70, .30)
    for yy in (340, 372, 404, 436): _ell(c, ox - 2, yy, 3.6, 3.6); c.fill()
    c.move_to(ox + 26, 352); c.line_to(ox + 44, 352); c.line_to(ox + 40, 345); c.close_path(); c.set_source_rgb(.95, .80, .35); c.fill()
    for col, lw in ((kurta_d, 30), (kurta, 25)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(ox - 58, 330); c.line_to(ox - 74, 410); c.line_to(ox - 30, 438); c.stroke()
    _rr(c, ox - 52, 400, 52, 66, 4); _fs(c, (.18, .30, .52))
    c.set_source_rgb(.95, .82, .40); c.rectangle(ox - 46, 418, 40, 3); c.fill(); c.rectangle(ox - 46, 426, 30, 2); c.fill()
    _ell(c, ox - 24, 440, 12, 10); _fs(c, skin, skin_d, 1.5)
    sx, sy = ox + 56, 330; ang = math.atan2(tip[1] - sy, tip[0] - sx); up = point
    a1 = (1 - up) * math.radians(82) + up * (ang * 0.55 + math.radians(8) * 0.45)
    ex, ey = sx + 70 * math.cos(a1), sy + 70 * math.sin(a1)
    a2 = (1 - up) * math.radians(35) + up * ang; hx, hy = ex + 58 * math.cos(a2), ey + 58 * math.sin(a2)
    for col, lw in ((kurta_d, 30), (kurta, 25)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(sx, sy); c.line_to(ex, ey); c.line_to(hx, hy); c.stroke()
    Lp = 165 if up > 0.3 else 120
    c.set_source_rgb(.40, .25, .12); c.set_line_width(5.5); c.move_to(hx, hy); c.line_to(hx + Lp * math.cos(a2), hy + Lp * math.sin(a2)); c.stroke()
    c.set_source_rgb(.95, .95, .92); _ell(c, hx + Lp * math.cos(a2), hy + Lp * math.sin(a2), 3.5, 3.5); c.fill()
    _ell(c, hx, hy, 13, 12); _fs(c, skin, skin_d, 1.5)
    c.rectangle(ox - 14, 270, 28, 44); c.set_source_rgb(*skin_d); c.fill()
    c.move_to(ox - 22, 304); c.line_to(ox, 324); c.line_to(ox + 22, 304); c.line_to(ox + 18, 296); c.line_to(ox, 314); c.line_to(ox - 18, 296); c.close_path(); _fs(c, kurta, (.55, .50, .42), 1.5)
    c.save(); c.translate(ox, 285); c.rotate(sway); c.translate(-ox, -285)
    _ell(c, ox - 50, 228, 9, 14); _fs(c, skin, skin_d, 1.6); _ell(c, ox + 50, 228, 9, 14); _fs(c, skin, skin_d, 1.6)
    c.move_to(ox - 48, 215); c.curve_to(ox - 50, 260, ox - 30, 292, ox, 292); c.curve_to(ox + 30, 292, ox + 50, 260, ox + 48, 215)
    c.curve_to(ox + 48, 175, ox + 28, 162, ox, 162); c.curve_to(ox - 28, 162, ox - 48, 175, ox - 48, 215); c.close_path()
    g = cairo.RadialGradient(ox - 8, 215, 10, ox, 230, 70); g.add_color_stop_rgb(0, .90, .70, .54); g.add_color_stop_rgb(1, *skin_d)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(.45, .30, .20); c.set_line_width(1.8); c.stroke()
    c.move_to(ox - 50, 222); c.curve_to(ox - 58, 168, ox - 20, 146, ox + 14, 150); c.curve_to(ox + 46, 154, ox + 58, 182, ox + 50, 222)
    c.curve_to(ox + 46, 200, ox + 38, 186, ox + 22, 182); c.curve_to(ox + 4, 190, ox - 22, 186, ox - 30, 180); c.curve_to(ox - 40, 192, ox - 46, 206, ox - 50, 222); c.close_path()
    _fs(c, (.17, .13, .11), (.10, .08, .07), 1.5)
    c.set_source_rgba(.80, .80, .80, .85); c.set_line_width(3)
    for k in (-1, 1): c.move_to(ox + k * 49, 208); c.line_to(ox + k * 50, 228); c.stroke()
    c.set_source_rgb(.88, .16, .10); _ell(c, ox, 200, 3, 7); c.fill(); c.set_source_rgb(.98, .85, .30); _ell(c, ox, 196, 1.6, 1.6); c.fill()
    c.set_source_rgb(.15, .11, .09); c.set_line_width(4)
    c.move_to(ox - 33, 209); c.curve_to(ox - 26, 204, ox - 16, 204, ox - 9, 208); c.stroke(); c.move_to(ox + 9, 208); c.curve_to(ox + 16, 204, ox + 26, 204, ox + 33, 209); c.stroke()
    for k in (-1, 1):
        ex_, ey_ = ox + k * 19, 225
        if blink: c.set_source_rgb(.15, .11, .09); c.set_line_width(2.2); c.move_to(ex_ - 7, ey_); c.line_to(ex_ + 7, ey_); c.stroke()
        else:
            _ell(c, ex_, ey_, 8, 5.5); c.set_source_rgb(.98, .97, .95); c.fill(); _ell(c, ex_ + 1, ey_, 4.2, 4.6); c.set_source_rgb(.25, .16, .10); c.fill()
            _ell(c, ex_ + 1, ey_, 2, 2.2); c.set_source_rgb(.05, .04, .03); c.fill(); _ell(c, ex_ + 2.4, ey_ - 1.6, 1.1, 1.1); c.set_source_rgb(1, 1, 1); c.fill()
    c.set_source_rgb(.25, .18, .12); c.set_line_width(2.4)
    for k in (-1, 1): _rr(c, ox + k * 19 - 14, 214, 28, 22, 8); c.stroke()
    c.move_to(ox - 5, 223); c.curve_to(ox - 2, 219, ox + 2, 219, ox + 5, 223); c.stroke()
    c.move_to(ox - 33, 222); c.line_to(ox - 46, 220); c.stroke(); c.move_to(ox + 33, 222); c.line_to(ox + 46, 220); c.stroke()
    c.set_source_rgb(*skin_d); c.set_line_width(2.4); c.move_to(ox + 1, 232); c.curve_to(ox - 3, 244, ox - 8, 250, ox - 2, 253); c.curve_to(ox + 2, 254, ox + 6, 252, ox + 7, 250); c.stroke()
    c.set_source_rgba(.92, .45, .40, .18); _ell(c, ox - 30, 248, 9, 6); c.fill(); _ell(c, ox + 30, 248, 9, 6); c.fill()
    mo = 1.5 + 12 * mouth; c.set_source_rgb(.45, .13, .13); _ell(c, ox, 270 + mo * 0.3, 12, mo / 2 + 1); c.fill()
    if mouth > 0.3: c.set_source_rgb(.97, .95, .92); c.rectangle(ox - 8, 266 + mo * 0.3 - mo / 2 + 1, 16, 3); c.fill()
    c.set_source_rgb(.15, .11, .09)
    c.move_to(ox - 22, 262); c.curve_to(ox - 12, 252, ox - 3, 255, ox, 258); c.curve_to(ox + 3, 255, ox + 12, 252, ox + 22, 262)
    c.curve_to(ox + 12, 260, ox + 4, 261, ox, 262); c.curve_to(ox - 4, 261, ox - 12, 260, ox - 22, 262); c.fill()
    c.restore()
    return np.ndarray((TH_, TW_, 4), np.uint8, s.get_data()).copy()
def blend_pm(f, a, x, y):
    h, w = a.shape[:2]; x1, y1 = min(W, x + w), min(H, y + h); a = a[:y1 - y, :x1 - x]
    al = a[..., 3:4].astype(np.float32) / 255
    f[y:y1, x:x1] = (f[y:y1, x:x1].astype(np.float32) * (1 - al) + a[..., :3]).clip(0, 255).astype(np.uint8)

# ---------------- scene ----------------
class Scene:
    def __init__(self, L, B):
        self.L, self.B = L, B
        self.bg = background(L['abhyas'])
        self.NF = int(B['total'] * FPS); hop = SR // FPS; aud = B['aud']
        env = np.array([np.sqrt(np.mean((aud[i * hop:(i + 1) * hop] / 32768) ** 2)) if i * hop < len(aud) else 0 for i in range(self.NF)])
        env = np.clip(env / (np.percentile(env[env > 0], 90) + 1e-9), 0, 1); self.env = np.convolve(env, [0.25, 0.5, 0.25], 'same')
        self.segs = []; by = {}
        for r in L['board']: by.setdefault(r['page'], []).append(r['segments'])
        for pg, rows in by.items():
            size = 34
            while size > 20:
                ok = all(sum(text_img(s['text'].strip(), 'kalam', size, COL[s['color']]).shape[1] + int(size * 0.3 * (len(s['text']) - len(s['text'].lstrip()))) for s in row) <= BX1 - BX0 - 60 for row in rows)
                if ok and len(rows) * size * 1.42 < BY1 - BY0 - 36: break
                size -= 1
            y = BY0 + 20; lh = size * 1.42
            for ri, row in enumerate(rows):
                x = BX0 + 28
                for s in row:
                    x += int(size * 0.3 * (len(s['text']) - len(s['text'].lstrip())))
                    big = ri == 0 and s['color'] == 'YE' and pg > 0
                    im = text_img(s['text'].strip(), 'kalam', size + (4 if big else 0), COL[s['color']], chalk=True, ycrop=False)
                    t0 = B['ptime'][(s['line'], s['phrases'][0])][0]; t1 = B['ptime'][(s['line'], s['phrases'][1])][1]
                    self.segs.append(dict(page=pg, img=im, x=x, y=int(y), t0=t0, t1=max(t1, t0 + 0.4))); x += im.shape[1]
                y += lh * (1.15 if ri == 0 else 1)
        self.caps = []
        for p in B['plan']:
            line = next(l for l in L['lines'] if l['n'] == p['n'])
            sents = [x.strip() for x in re.split(r'(?<=[।?])\s+', p['cap']) if x.strip()]
            groups = []; cur = ''
            for s_ in sents:
                if cur and len(cur) + len(s_) > 62: groups.append(cur); cur = s_
                else: cur = (cur + ' ' + s_).strip()
            groups.append(cur); tot = sum(ak(g) for g in groups); t0 = p['s']
            for g in groups:
                d = (p['e'] - p['s']) * ak(g) / tot; self.caps.append((t0 - 0.1, t0 + d + 0.3, g)); t0 += d
        self._cc = {}
        raise_ = np.zeros(self.NF); tips = [None] * self.NF
        for fi in range(self.NF):
            t = fi / FPS
            for sg in self.segs:
                if sg['t0'] <= t <= sg['t1']:
                    fr = (t - sg['t0']) / (sg['t1'] - sg['t0']); raise_[fi] = 1
                    tips[fi] = (sg['x'] + sg['img'].shape[1] * fr, sg['y'] + sg['img'].shape[0] * 0.55)
        self.point = np.convolve(raise_, np.ones(11) / 11, 'same'); last = (700, 330)
        for fi in range(self.NF):
            if tips[fi] is None: tips[fi] = last
            else: last = tips[fi]
        self.tx = np.convolve([p[0] for p in tips], np.ones(5) / 5, 'same'); self.ty = np.convolve([p[1] for p in tips], np.ones(5) / 5, 'same')

    def frame(self, fi):
        t = fi / FPS; f = self.bg.copy(); ps = self.B['page_start']
        pg = max(k for k, v in ps.items() if t >= v)
        for sg in self.segs:
            if sg['page'] == pg and t >= sg['t0']: blend(f, sg['img'], sg['x'], sg['y'], frac=min(1, (t - sg['t0']) / (sg['t1'] - sg['t0'])))
        if pg > 0 and t - ps[pg] < PAGE_GAP:
            k = 1 - (t - ps[pg]) / PAGE_GAP
            for sg in self.segs:
                if sg['page'] == pg - 1: blend(f, sg['img'], sg['x'], sg['y'], alpha=k)
        e = self.env[min(fi, self.NF - 1)]
        blend_pm(f, teacher(e, (fi % 131) in (0, 1, 2, 3), self.point[fi], (self.tx[fi], self.ty[fi]), 0.025 * math.sin(t * 1.3) * (0.4 + 0.6 * e)), TX0, TY0)
        f[H - CAP_H:] = (f[H - CAP_H:].astype(np.float32) * 0.18 + np.array([20, 30, 45]) * 0.82).astype(np.uint8)
        for a, b, txt in self.caps:
            if a <= t <= b:
                if txt not in self._cc: self._cc[txt] = text_img(txt, 'noto', 27, (255, 255, 255, 255))
                im = self._cc[txt]; blend(f, im, (W - im.shape[1]) // 2, H - CAP_H + (CAP_H - im.shape[0]) // 2)
        return f

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['check', 'script', 'stills', 'render'])
    ap.add_argument('lesson'); ap.add_argument('audio', nargs='?'); ap.add_argument('times', nargs='*', type=float)
    ap.add_argument('--line-audio', action='append', default=[]); ap.add_argument('--allow-guess', action='store_true'); ap.add_argument('--out')
    ap.add_argument('--main-has-all', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'check': sys.exit(cmd_check(a.lesson))
    if a.cmd == 'script': sys.exit(cmd_script(a.lesson))
    L, errs = load_lesson(a.lesson)
    if errs: sys.exit('पाठ-फ़ाइल में त्रुटि:\n' + '\n'.join(errs))
    la = dict(x.split('=', 1) for x in a.line_audio)
    B = build(L, a.audio, la, a.allow_guess, a.main_has_all)
    print(f'कुल अवधि {B["total"]:.1f} से.; पंक्तियाँ {len(B["plan"])}' + ('; ⚠ पंक्ति-विभाजन अनुमान से' if B['guessed'] else ''))
    if B['approx_lines']: print('⚠ इन पंक्तियों में शब्द-समय अनुपात से बाँटा (रिकॉर्डिंग में ठहराव phrase-संख्या से मेल नहीं):', B['approx_lines'])
    sc = Scene(L, B)
    if a.cmd == 'stills':
        for s in a.times: cv2.imwrite(f'still_{s:.1f}.jpg', sc.frame(int(s * FPS)))
        return
    out = a.out or f'Rachananuvad Abhyas {L["abhyas"]} - Sanskrit Darshan.mp4'
    wav = '/tmp/_ml_narr.wav'
    with wave.open(wav, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(B['aud'].clip(-32768, 32767).astype(np.int16).tobytes())
    tmp = out[:-4] + '.part.mp4'
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    for fi in range(sc.NF): pr.stdin.write(sc.frame(fi).tobytes())
    pr.stdin.close(); rc = pr.wait()
    if rc != 0: sys.exit('ffmpeg विफल')
    os.replace(tmp, out); print('बन गया:', out)

if __name__ == '__main__':
    main()
