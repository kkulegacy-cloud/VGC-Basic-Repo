#!/usr/bin/env python3
"""Procedural soundtrack + SFX for VGC-FT01 (no samples, no external services).
Outputs project/assets/audio/music.wav and sfx.wav (44.1 kHz, 16-bit stereo, 20.0 s).
Cue times mirror the scene timings in project/index.html (single source: CUES below)."""
import wave, pathlib
import numpy as np

SR = 44100
DUR = 20.0
N = int(SR * DUR)
OUT = pathlib.Path(__file__).resolve().parent.parent / "project" / "assets" / "audio"
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(7)  # seeded: identical output every run

def t_of(n): return np.arange(n) / SR
def env_ad(n, a, d):
    t = t_of(n); e = np.minimum(t / max(a, 1e-4), 1.0) * np.exp(-t / d); return e
def lp(x, fc):  # one-pole low-pass, scalar cutoff
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x): s = (1 - a) * v + a * s; y[i] = s
    return y
def lp_sweep(x, f0, f1):  # time-varying low-pass
    fc = np.linspace(f0, f1, len(x)); a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x): s = (1 - a[i]) * v + a[i] * s; y[i] = s
    return y
def hp(x, fc): return x - lp(x, fc)
def place(buf, snd, at, gain=1.0, pan=0.0):
    i = int(at * SR); j = min(N, i + len(snd))
    if i >= N: return
    seg = snd[: j - i] * gain
    buf[0, i:j] += seg * (1 - max(pan, 0)); buf[1, i:j] += seg * (1 + min(pan, 0))

# ------------------------------------------------------------------ SFX
def pop(f=520):
    n = int(0.22 * SR); t = t_of(n)
    fr = f * (0.6 + 0.4 * np.exp(-t * 28))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env_ad(n, 0.002, 0.05) * 0.9
def tap(f=2300):
    n = int(0.06 * SR); t = t_of(n)
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.01 * t)) * env_ad(n, 0.001, 0.012) * 0.55
def whoosh(dur=0.55, f0=500, f1=5500):
    n = int(dur * SR); x = rng.standard_normal(n)
    y = hp(lp_sweep(x, f0, f1), 250)
    t = t_of(n); e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.6
    return y / (np.abs(y).max() + 1e-9) * e * 0.8
def riser(dur=0.8):
    n = int(dur * SR); t = t_of(n); x = rng.standard_normal(n)
    y = lp_sweep(x, 300, 7000); y /= np.abs(y).max() + 1e-9
    tone = np.sin(2 * np.pi * np.cumsum(np.linspace(180, 900, n)) / SR) * 0.25
    return (y * 0.6 + tone) * (t / dur) ** 2.2 * 0.7
def impact():
    n = int(0.9 * SR); t = t_of(n)
    fr = 48 + 70 * np.exp(-t * 18)
    thump = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 5.5)
    body = hp(lp(rng.standard_normal(n), 2200), 120) * np.exp(-t * 22) * 0.5
    return (thump + body) * 0.95
def soft_swell(dur=1.6):
    n = int(dur * SR); t = t_of(n)
    c = np.array([220.0, 277.18, 329.63, 440.0])  # soft A-major-ish swell, no chime attack
    y = sum(np.sin(2 * np.pi * f * t) for f in c) / len(c)
    return y * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2 * 0.5

# absolute cue times (s): scene starts 0 / 3.0 / 5.3 / 9.5 / 14.1 / 17.1
CUES = [
    ("tap", 0.00, 0.5, -0.2),   # S1 card in
    ("whoosh", 0.00, 0.45, 0.0),
    ("pop", 1.70, 0.7, 0.2),    # S1 coin
    ("pop", 2.00, 0.85, 0.0),   # S1 "?"
    ("whoosh", 2.72, 0.5, 0.0),
    ("whoosh", 3.00, 0.6, 0.0),  # S2 enter
    ("pop", 3.70, 0.85, 0.0),    # "deductible."
    ("tap", 4.10, 0.4, 0.0),     # underline
    ("whoosh", 5.02, 0.45, 0.0),
    ("whoosh", 5.30, 0.5, -0.1),  # S3
    ("tap", 6.20, 0.55, -0.2),    # step 1
    ("tap", 7.60, 0.55, 0.2),     # step 2
    ("whoosh", 9.22, 0.45, 0.0),
    ("whoosh", 9.50, 0.5, 0.0),   # S4
    ("pop", 10.00, 0.6, 0.0),     # RM5,000 lands
    ("tap", 10.10, 0.3, 0.0),
    ("tap", 11.40, 0.5, -0.2),    # fill A
    ("tap", 12.50, 0.5, 0.2),     # fill B
    ("whoosh", 13.82, 0.45, 0.0),
    ("whoosh", 14.10, 0.5, 0.0),  # S5
    ("riser", 14.85, 0.8, 0.0),
    ("impact", 15.60, 0.9, 0.0),  # slash lands
    ("whoosh", 16.85, 0.45, 0.0),
    ("whoosh", 17.10, 0.5, 0.0),  # S6
    ("pop", 18.30, 0.7, 0.0),     # tick
    ("swell", 18.20, 0.5, 0.0),
]
sfx = np.zeros((2, N))
makers = {"tap": tap, "pop": pop, "whoosh": whoosh, "riser": riser, "impact": impact, "swell": soft_swell}
variants = {"whoosh": [lambda: whoosh(0.55, 500, 5500), lambda: whoosh(0.5, 700, 4200), lambda: whoosh(0.6, 400, 6500)],
            "pop": [lambda: pop(520), lambda: pop(610), lambda: pop(460)],
            "tap": [lambda: tap(2300), lambda: tap(2700)]}
cnt = {}
for kind, at, g, pan in CUES:
    k = cnt.get(kind, 0); cnt[kind] = k + 1
    snd = variants[kind][k % len(variants[kind])]() if kind in variants else makers[kind]()
    place(sfx, snd, at, g, pan)

# ------------------------------------------------------------------ MUSIC (calm synth bed, 90 BPM)
BPM = 90; beat = 60 / BPM
def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
CHORDS = [  # (start, end, root midi, chord tones)
    (0.0, 5.3, 45, [57, 60, 64, 67, 71]),    # Am9
    (5.3, 9.5, 41, [53, 57, 60, 64, 67]),    # Fmaj9
    (9.5, 14.1, 48, [55, 60, 64, 67, 71]),   # Cmaj7
    (14.1, 17.1, 43, [55, 59, 62, 66, 69]),  # G6/9
    (17.1, 20.0, 45, [57, 60, 64, 67, 71]),  # Am9 resolve
]
music = np.zeros((2, N)); t = t_of(N)
def pad_voice(f, det):
    y = np.zeros(N)
    for h in range(1, 7):
        y += np.sin(2 * np.pi * f * h * (1 + det) * t) / h ** 1.7
    return y
for (s, e, root, tones) in CHORDS:
    seg = np.zeros(N)
    for i, m in enumerate(tones):
        f = mtof(m)
        v = pad_voice(f, 0.0015) + pad_voice(f, -0.0015)
        seg += v * (0.5 if i else 0.4)
    a, r = 0.9, 1.1
    g = np.clip((t - s) / a, 0, 1) * np.clip((e + 0.4 - t) / r, 0, 1)
    g = np.where(t >= s, g, 0)
    seg *= g
    bass = np.sin(2 * np.pi * mtof(root) * t) * g * 0.9 + np.sin(2 * np.pi * mtof(root + 12) * t) * g * 0.25
    music[0] += seg * 0.06 + bass * 0.10; music[1] += seg * 0.06 + bass * 0.10
# pad brightness grows over time (hook -> isi -> penutup)
bright = np.clip(t / 12.0, 0, 1)
# soft plucks (arpeggio), enter at S3, thicker at S4, thin out at S6
def pluck(f):
    n = int(0.9 * SR); tt = t_of(n)
    return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)) * env_ad(n, 0.004, 0.22)
step = beat / 2
k = 0
tm = 5.3
while tm < 18.0:
    for (s, e, root, tones) in CHORDS:
        if s <= tm < e:
            arp = [tones[1], tones[2], tones[3], tones[4], tones[3], tones[2]]
            m = arp[k % len(arp)] + (12 if tm > 9.5 else 0)
            lvl = 0.05 if tm < 9.5 else 0.07
            if tm > 17.1: lvl *= max(0.0, 1 - (tm - 17.1) / 0.9)
            place(music, pluck(mtof(m)), tm, lvl, pan=(-0.3 if k % 2 else 0.3))
    k += 1; tm += step
# air movement: low filtered noise bed
air = lp(rng.standard_normal(N), 900) * 0.012 * (0.6 + 0.4 * np.sin(2 * np.pi * t / 8.0))
music[0] += air; music[1] += air
# fade out last 0.8 s
fade = np.clip((DUR - t) / 0.8, 0, 1); music *= fade; sfx *= fade

def finalize(x, peak_db):
    pk = np.abs(x).max(); x = x / pk * (10 ** (peak_db / 20)); return x
music = finalize(music, -9.0)
sfx = finalize(sfx, -4.5)

def write_wav(path, x):
    pcm = (np.clip(x.T, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
write_wav(OUT / "music.wav", music); write_wav(OUT / "sfx.wav", sfx)
print("music peak dBFS", 20 * np.log10(np.abs(music).max()), "sfx peak dBFS", 20 * np.log10(np.abs(sfx).max()))
