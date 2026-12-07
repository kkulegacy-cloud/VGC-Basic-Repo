#!/usr/bin/env python3
"""Procedural soundtrack + SFX for VGC-FT01 (no samples, no external services).
Outputs project/assets/audio/music.wav and sfx.wav (44.1 kHz, 16-bit stereo, 26.0 s). Ducks under the VO (speech windows measured from the VO with ffmpeg silencedetect).
Cue times mirror the scene timings in project/index.html (single source: CUES below)."""
import wave, pathlib
import numpy as np

SR = 44100
DUR = 26.0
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

# absolute cue times (s): scene starts 0 / 3.7 / 6.0 / 11.8 / 19.4 / 22.7. Whooshes sit in VO pauses.
CUES = [
    ("tap", 0.00, 0.35, -0.2),
    ("pop", 2.50, 0.6, 0.2),     # S1 coin
    ("pop", 3.00, 0.7, 0.0),     # S1 "?"
    ("whoosh", 3.40, 0.6, 0.0),  # pause 3.26-3.82 -> S2
    ("pop", 4.65, 0.6, 0.0),     # "deductible."
    ("tap", 5.30, 0.35, 0.0),
    ("whoosh", 5.45, 0.6, 0.0),  # pause 5.46-5.95 -> S3
    ("tap", 7.70, 0.45, -0.2),   # step 1
    ("tap", 9.30, 0.45, 0.2),    # step 2
    ("whoosh", 11.35, 0.6, 0.0), # pause 11.43-11.92 -> S4
    ("pop", 14.10, 0.55, 0.0),   # RM5,000 lands
    ("tap", 14.95, 0.45, -0.2),  # fill A
    ("tap", 16.95, 0.45, 0.2),   # fill B
    ("whoosh", 19.15, 0.6, 0.0), # pause 19.32-19.73 -> S5
    ("impact", 21.85, 0.35, 0.0),# slash
    ("whoosh", 22.40, 0.6, 0.0), # pause 22.43-22.82 -> S6
    ("pop", 24.70, 0.5, 0.0),    # tick
    ("swell", 24.90, 0.4, 0.0),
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
    (0.0, 6.0, 45, [57, 60, 64, 67, 71]),     # Am9
    (6.0, 11.8, 41, [53, 57, 60, 64, 67]),    # Fmaj9
    (11.8, 19.4, 48, [55, 60, 64, 67, 71]),   # Cmaj7
    (19.4, 22.7, 43, [55, 59, 62, 66, 69]),   # G6/9
    (22.7, 26.0, 45, [57, 60, 64, 67, 71]),   # Am9 resolve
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
tm = 6.0
while tm < 24.0:
    for (s, e, root, tones) in CHORDS:
        if s <= tm < e:
            arp = [tones[1], tones[2], tones[3], tones[4], tones[3], tones[2]]
            m = arp[k % len(arp)] + (12 if tm > 11.8 else 0)
            lvl = 0.05 if tm < 11.8 else 0.07
            if tm > 22.7: lvl *= max(0.0, 1 - (tm - 22.7) / 1.2)
            place(music, pluck(mtof(m)), tm, lvl, pan=(-0.3 if k % 2 else 0.3))
    k += 1; tm += step
# air movement: low filtered noise bed
air = lp(rng.standard_normal(N), 900) * 0.012 * (0.6 + 0.4 * np.sin(2 * np.pi * t / 8.0))
music[0] += air; music[1] += air
# fade out last 0.8 s
# VO ducking: speech windows (VO silencedetect, noise -38 dB, d>=0.18 s)
SPEECH = [(0,1.03),(1.45,3.26),(3.82,5.46),(5.95,11.43),(11.92,14.33),(14.80,16.60),(16.84,19.32),(19.73,20.63),(20.93,22.43),(22.82,25.10)]
mask = np.zeros(N)
for a_, b_ in SPEECH: mask[int(a_*SR):int(b_*SR)] = 1.0
mask = lp(mask, 6.0)  # ~25 ms-scale smoothing, no clicks
music *= (1.0 - 0.62 * mask)   # music -8.4 dB under speech
sfx *= (1.0 - 0.45 * mask)     # SFX -5 dB under speech
fade = np.clip((DUR - t) / 1.0, 0, 1); music *= fade; sfx *= fade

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
