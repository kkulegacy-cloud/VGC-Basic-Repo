#!/usr/bin/env python3
"""Generates project/compositions/s1..s6.html from one shared style block.
Output files are plain HyperFrames scene files and can be edited directly;
re-running this script overwrites them. Version: v1 (frame checkpoint)."""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "project" / "compositions"
OUT.mkdir(exist_ok=True)

SHARED_CSS = """
    #root{position:absolute;inset:0;font-family:'Inter',sans-serif;color:#f2fbff;}
    .stage{position:absolute;inset:0;}
    .safe{position:absolute;left:120px;top:288px;width:768px;height:960px;}
    .chip{position:absolute;left:0;top:0;height:60px;padding:0 28px;border-radius:30px;display:flex;align-items:center;
      font-weight:700;font-size:28px;letter-spacing:.16em;color:#8cdfff;
      background:rgba(10,30,54,.78);border:2px solid rgba(140,223,255,.5);}
    .glass{position:absolute;border-radius:44px;
      background:linear-gradient(150deg,rgba(24,62,104,.82),rgba(13,35,63,.74));
      border:2px solid rgba(140,223,255,.38);
      box-shadow:0 36px 80px rgba(3,10,22,.5),inset 0 2px 0 rgba(255,255,255,.28);
      backdrop-filter:blur(22px);}
    .ln{display:block;overflow:hidden;padding:0 0 .22em;margin-bottom:-.22em;}
    .ln>span{display:block;}
    .acc{color:#8cdfff;}
    .dim{color:rgba(242,251,255,.62);}
    .h{position:absolute;left:0;width:768px;font-weight:800;letter-spacing:-.025em;line-height:1.12;}
"""

def scene(n, dur, body, script):
    html = f"""<template>
  <style>{SHARED_CSS}
{{EXTRA}}
  </style>
  <div id="root" data-composition-id="s{n}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{script}
    window.__timelines["s{n}"] = tl;
  </script>
</template>
"""
    return html

def write(n, dur, extra, body, script):
    (OUT / f"s{n}.html").write_text(scene(n, dur, body, script).replace("{EXTRA}", extra))

EXIT = lambda n, t: f'tl.to("#s{n}-stage", {{ y: -50, opacity: 0, duration: 0.28, ease: "power2.in" }}, {t});'

# ---------------------------------------------------------------- S1 HOOK 0-3.0
write(1, 3.0, """
    #s1-card{left:0;top:96px;width:768px;height:300px;}
    #s1-card .ico{position:absolute;left:36px;top:36px;width:92px;height:92px;border-radius:26px;background:#8cdfff;}
    #s1-card .ico::before,#s1-card .ico::after{content:'';position:absolute;background:#102945;border-radius:6px;}
    #s1-card .ico::before{left:38px;top:20px;width:16px;height:52px;}
    #s1-card .ico::after{left:20px;top:38px;width:52px;height:16px;}
    #s1-card .ttl{position:absolute;left:156px;top:52px;font-weight:800;font-size:44px;letter-spacing:.06em;}
    #s1-card .bar{position:absolute;left:36px;height:22px;border-radius:11px;background:rgba(242,251,255,.22);}
    #s1-h{top:450px;font-size:70px;}
    #s1-pay{left:0;top:810px;width:768px;height:150px;border-radius:40px;}
    #s1-pay .coin{position:absolute;left:34px;top:30px;width:90px;height:90px;border-radius:50%;background:#8cdfff;color:#102945;
      font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center;}
    #s1-pay .lbl{position:absolute;left:150px;top:52px;font-weight:700;font-size:38px;}
    #s1-pay .sub{position:absolute;left:150px;top:88px;font-weight:500;font-size:28px;color:rgba(242,251,255,.7);}
    #s1-q{position:absolute;right:36px;top:8px;font-weight:800;font-size:128px;color:#8cdfff;}
""", """
    <div class="stage" id="s1-stage"><div class="safe">
      <div class="chip" id="s1-chip">KAUNTER HOSPITAL</div>
      <div class="glass" id="s1-card">
        <div class="ico"></div><div class="ttl">MEDICAL CARD</div>
        <div class="bar" style="top:176px;width:470px"></div>
        <div class="bar" style="top:222px;width:300px"></div>
      </div>
      <h1 class="h" id="s1-h">
        <span class="ln"><span>Ada Medical Card,</span></span>
        <span class="ln"><span>tapi kat kaunter</span></span>
        <span class="ln"><span class="acc">masih kena bayar?</span></span>
      </h1>
      <div class="glass" id="s1-pay">
        <div class="coin" id="s1-coin">RM</div>
        <div class="lbl">Bayar di kaunter</div>
        <div id="s1-q">?</div>
      </div>
    </div></div>""", f"""
    tl.fromTo("#s1-card", {{ x: -90, opacity: 1 }}, {{ x: 0, opacity: 1, duration: 0.55, ease: "power3.out" }}, 0);
    tl.fromTo("#s1-h .ln:nth-child(1)>span", {{ yPercent: 0 }}, {{ yPercent: 0, duration: 0.01 }}, 0.0);
    tl.fromTo("#s1-h .ln:nth-child(2)>span", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.45, ease: "power4.out" }}, 1.4);
    tl.fromTo("#s1-h .ln:nth-child(3)>span", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.45, ease: "power4.out" }}, 2.5);
    tl.fromTo("#s1-pay", {{ x: 160, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, 2.3);
    tl.fromTo("#s1-coin", {{ scale: 0.4 }}, {{ scale: 1, duration: 0.4, ease: "back.out(2.2)" }}, 2.5);
    tl.fromTo("#s1-q", {{ scale: 0, rotation: -20, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.45, ease: "back.out(2.6)" }}, 3.0);
    tl.to("#s1-stage", {{ y: -50, opacity: 0, duration: 0.28, ease: "power2.in" }}, 3.4);""")


# ---------------------------------------------------------------- S2 PERSOALAN 3.0-5.3 (2.3s)
write(2, 2.3, """
    #s2-panel{left:0;top:150px;width:768px;height:620px;}
    #s2-ring{position:absolute;right:56px;top:46px;width:150px;height:150px;}
    #s2-a{left:56px;top:250px;width:660px;font-size:72px;font-weight:700;letter-spacing:-.01em;}
    #s2-b{left:56px;top:350px;width:680px;font-size:104px;color:#8cdfff;}
    #s2-line{position:absolute;left:62px;top:520px;width:600px;height:10px;border-radius:5px;background:#8cdfff;transform-origin:left center;}
""", """
    <div class="stage" id="s2-stage"><div class="safe">
      <div class="chip" id="s2-chip">PERSOALAN</div>
      <div class="glass" id="s2-panel">
        <svg id="s2-ring" viewBox="0 0 150 150" fill="none" stroke="#8cdfff" stroke-width="10" stroke-linecap="round">
          <circle cx="62" cy="62" r="44" id="s2-circ"/><line x1="96" y1="96" x2="132" y2="132" id="s2-handle"/></svg>
        <div class="h" id="s2-a"><span class="ln"><span>Itu mungkin</span></span></div>
        <div class="h" id="s2-b"><span class="ln"><span>deductible.</span></span></div>
        <div id="s2-line"></div>
      </div>
    </div></div>""", f"""
    tl.fromTo("#s2-chip", {{ y: -20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, 0.05);
    tl.fromTo("#s2-panel", {{ y: 120, opacity: 0, scale: 0.94 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" }}, 0);
    tl.fromTo("#s2-ring", {{ x: 90, y: 60, scale: 0.6, opacity: 0 }}, {{ x: 0, y: 0, scale: 1, opacity: 1, duration: 0.6, ease: "back.out(1.8)" }}, 0.15);
    tl.fromTo("#s2-a .ln>span", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.45, ease: "power4.out" }}, 0.1);
    tl.fromTo("#s2-b .ln>span", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.5, ease: "power4.out" }}, 0.95);
    tl.fromTo("#s2-line", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.inOut" }}, 1.6);
    tl.to("#s2-ring", {{ scale: 1.1, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 1.8);
    tl.to("#s2-stage", {{ y: -50, opacity: 0, duration: 0.28, ease: "power2.in" }}, 2.0);""")


# ---------------------------------------------------------------- S3 PENERANGAN 5.3-9.5 (4.2s)
write(3, 4.2, """
    #s3-t{top:96px;font-size:54px;font-weight:700;letter-spacing:-.015em;line-height:1.22;color:rgba(242,251,255,.66);}
    #s3-t b{font-weight:800;color:#f2fbff;}
    #s3-t .hl{color:rgba(242,251,255,.66);}
    #s3-s1{left:0;top:520px;width:768px;height:190px;}
    #s3-s2{left:0;top:770px;width:768px;height:190px;}
    .step .num{position:absolute;left:34px;top:46px;width:96px;height:96px;border-radius:50%;
      font-weight:800;font-size:46px;display:flex;align-items:center;justify-content:center;}
    .step .k{position:absolute;left:164px;top:38px;font-weight:800;font-size:32px;letter-spacing:.12em;}
    .step .v{position:absolute;left:164px;top:86px;font-weight:600;font-size:38px;line-height:1.2;width:570px;}
    #s3-s1 .num{background:#8cdfff;color:#102945;} #s3-s1 .k{color:#8cdfff;}
    #s3-s2 .num{background:#d6e4ff;color:#102945;} #s3-s2 .k{color:#d6e4ff;}
    #s3-arrow{position:absolute;left:62px;top:712px;width:44px;height:56px;}
""", """
    <div class="stage" id="s3-stage"><div class="safe">
      <div class="chip" id="s3-chip">PENERANGAN</div>
      <div class="h" id="s3-t">Deductible ialah jumlah yang <span class="hl" id="s3-h1">anda bayar dulu</span>, sebelum <span class="hl" id="s3-h2">takaful tanggung baki bil yang layak.</span></div>
      <div class="glass step" id="s3-s1"><div class="num">1</div><div class="k">ANDA BAYAR DULU</div><div class="v">Jumlah deductible</div></div>
      <svg id="s3-arrow" viewBox="0 0 44 56" fill="none" stroke="#8cdfff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 4 V48 M6 32 L22 50 L38 32" id="s3-arpath"/></svg>
      <div class="glass step" id="s3-s2"><div class="num">2</div><div class="k">TAKAFUL TANGGUNG</div><div class="v">Baki bil yang layak</div></div>
    </div></div>""", f"""
    tl.fromTo("#s3-chip", {{ y: -20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, 0.0);
    tl.fromTo("#s3-t", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, 0.0);
    tl.to("#s3-h1", {{ color: "#8cdfff", duration: 0.3 }}, 1.7);
    tl.fromTo("#s3-s1", {{ x: -160, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, 1.7);
    tl.to("#s3-h1", {{ color: "rgba(242,251,255,.9)", duration: 0.3 }}, 3.0);
    tl.fromTo("#s3-arrow", {{ opacity: 0, y: -16 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, 3.0);
    tl.to("#s3-h2", {{ color: "#d6e4ff", duration: 0.3 }}, 3.3);
    tl.fromTo("#s3-s2", {{ x: 160, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, 3.3);
    tl.to("#s3-stage", {{ y: -50, opacity: 0, duration: 0.28, ease: "power2.in" }}, 5.5);""")


# ---------------------------------------------------------------- S4 CONTOH 9.5-14.1 (4.6s)
write(4, 4.6, """
    #s4-k{top:96px;font-size:42px;font-weight:700;letter-spacing:-.01em;}
    #s4-n{top:200px;font-size:168px;font-weight:800;color:#8cdfff;letter-spacing:-.04em;line-height:1;}
    #s4-bar{left:0;top:430px;width:768px;height:380px;}
    #s4-track{position:absolute;left:32px;top:196px;width:704px;height:96px;border-radius:24px;background:rgba(242,251,255,.12);
      border:2px solid rgba(140,223,255,.28);overflow:hidden;}
    #s4-fa{position:absolute;left:0;top:0;height:100%;width:264px;background:#8cdfff;transform-origin:left center;}
    #s4-fb{position:absolute;left:264px;top:0;height:100%;width:440px;background:rgba(214,228,255,.5);transform-origin:left center;}
    .lab{position:absolute;font-weight:700;font-size:30px;line-height:1.2;}
    #s4-la{left:32px;top:44px;width:300px;color:#8cdfff;}
    #s4-lb{left:372px;top:44px;width:364px;color:#d6e4ff;text-align:right;}
    #s4-ta{left:32px;top:318px;width:704px;font-size:34px;font-weight:600;line-height:1.25;color:rgba(242,251,255,.9);}
    #s4-sub{top:830px;width:700px;font-size:36px;font-weight:700;line-height:1.25;letter-spacing:-.01em;}
""", """
    <div class="stage" id="s4-stage"><div class="safe">
      <div class="chip" id="s4-chip">CONTOH</div>
      <div class="h" id="s4-k">Contohnya, deductible lima ribu ringgit.</div>
      <div class="h" id="s4-n">RM0</div>
      <div class="glass" id="s4-bar">
        <div class="lab" id="s4-la">Anda bayar dulu</div>
        <div class="lab" id="s4-lb">Ditanggung ikut had pelan</div>
        <div id="s4-track"><div id="s4-fa"></div><div id="s4-fb"></div></div>
        <div class="lab" id="s4-ta"><span class="acc">Lima ribu pertama</span> anda bayar,</div>
      </div>
      <div class="h" id="s4-sub">selebihnya ditanggung ikut had pelan.</div>
    </div></div>""", f"""
    const c = {{ v: 0 }};
    tl.fromTo("#s4-chip", {{ y: -20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, 0.1);
    tl.fromTo("#s4-k", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "power3.out" }}, 0.15);
    tl.fromTo("#s4-n", {{ y: 50, opacity: 0, scale: 0.9 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)" }}, 1.3);
    tl.to(c, {{ v: 5000, duration: 0.9, ease: "power2.out", onUpdate: () => {{ document.querySelector("#s4-n").textContent = "RM" + Math.round(c.v).toLocaleString("en-US"); }} }}, 1.4);
    tl.fromTo("#s4-bar", {{ y: 90, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, 2.6);
    tl.fromTo("#s4-la", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 3.0);
    tl.fromTo("#s4-fa", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.7, ease: "power3.inOut" }}, 3.1);
    tl.fromTo("#s4-ta", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.35 }}, 3.2);
    tl.fromTo("#s4-lb", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 5.0);
    tl.fromTo("#s4-fb", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.7, ease: "power3.inOut" }}, 5.1);
    tl.fromTo("#s4-sub", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 5.0);
    tl.to("#s4-stage", {{ y: -50, opacity: 0, duration: 0.28, ease: "power2.in" }}, 7.3);""")


# ---------------------------------------------------------------- S5 BUKAN DEPOSIT 14.1-17.1 (3.0s)
write(5, 3.0, """
    #s5-a{top:96px;font-size:92px;}
    #s5-tile{left:0;top:330px;width:768px;height:380px;}
    #s5-svg{position:absolute;left:234px;top:56px;width:300px;height:230px;}
    #s5-dep{position:absolute;left:0;width:768px;top:300px;text-align:center;font-weight:800;font-size:40px;letter-spacing:.2em;color:rgba(242,251,255,.8);}
    #s5-b{top:770px;font-size:58px;}
""", """
    <div class="stage" id="s5-stage"><div class="safe">
      <div class="chip" id="s5-chip">BUKAN DEPOSIT</div>
      <div class="h" id="s5-a"><span class="ln"><span>Ia bukan <span class="acc">deposit,</span></span></span></div>
      <div class="glass" id="s5-tile">
        <svg id="s5-svg" viewBox="0 0 300 230" fill="none" stroke-linecap="round" stroke-linejoin="round">
          <g id="s5-ret" stroke="#f2fbff" stroke-width="16" opacity="0.9"><path d="M92 62 H182 A58 58 0 0 1 182 178 H112"/><path d="M130 22 L88 62 L130 102"/></g>
          <line id="s5-slash" x1="40" y1="200" x2="262" y2="30" stroke="#8cdfff" stroke-width="20"/>
        </svg>
        <div id="s5-dep">DEPOSIT</div>
      </div>
      <div class="h" id="s5-b"><span class="ln"><span>jadi tak <span class="acc">dipulangkan.</span></span></span></div>
    </div></div>""", f"""
    tl.fromTo("#s5-chip", {{ y: -20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, 0.1);
    tl.fromTo("#s5-a .ln>span", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.5, ease: "power4.out" }}, 0.3);
    tl.fromTo("#s5-tile", {{ y: 100, opacity: 0, scale: 0.94 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" }}, 0.7);
    tl.fromTo("#s5-b .ln>span", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.5, ease: "power4.out" }}, 1.5);
    tl.fromTo("#s5-slash", {{ strokeDasharray: 290, strokeDashoffset: 290 }}, {{ strokeDashoffset: 0, duration: 0.3, ease: "power3.in" }}, 2.4);
    tl.to("#s5-tile", {{ x: 10, duration: 0.05, yoyo: true, repeat: 3, ease: "none" }}, 2.7);
    tl.to("#s5-ret", {{ opacity: 0.35, duration: 0.3 }}, 2.7);
    tl.to("#s5-stage", {{ y: -50, opacity: 0, duration: 0.28, ease: "power2.in" }}, 3.0);""")


# ---------------------------------------------------------------- S6 CTA 17.1-20.0 (2.9s) — ends on a hold, no exit
write(6, 2.9, """
    #s6-t{top:96px;font-size:84px;}
    #s6-card{left:0;top:560px;width:768px;height:320px;}
    .row{position:absolute;left:32px;width:704px;height:112px;border-radius:28px;display:flex;align-items:center;padding:0 32px;
      font-weight:700;font-size:38px;background:rgba(242,251,255,.1);border:2px solid rgba(242,251,255,.18);color:rgba(242,251,255,.75);}
    #s6-r1{top:36px;} #s6-r2{top:176px;background:rgba(140,223,255,.2);border-color:#8cdfff;color:#f2fbff;}
    #s6-r2 .tick{margin-left:auto;width:60px;height:60px;border-radius:50%;background:#8cdfff;display:flex;align-items:center;justify-content:center;}
    #s6-r1 .dot{margin-left:auto;width:60px;height:60px;border-radius:50%;border:4px solid rgba(242,251,255,.3);}
    #s6-cap{position:absolute;left:32px;top:312px;font-weight:600;font-size:30px;color:rgba(242,251,255,.7);}
""", """
    <div class="stage" id="s6-stage"><div class="safe">
      <div class="chip" id="s6-chip">SEMAK</div>
      <div class="h" id="s6-t">
        <span class="ln"><span>Semak <span class="acc">deductible</span></span></span>
        <span class="ln"><span>dalam pelan anda.</span></span>
      </div>
      <div class="glass" id="s6-card">
        <div class="row" id="s6-r1">Had pelan<div class="dot"></div></div>
        <div class="row" id="s6-r2">Deductible
          <div class="tick"><svg width="36" height="36" viewBox="0 0 36 36" fill="none" stroke="#102945" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path id="s6-chk" d="M7 19 L15 27 L30 9"/></svg></div></div>
      </div>
    </div></div>""", """
    tl.fromTo("#s6-chip", { y: -20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }, 0.1);
    tl.fromTo("#s6-t .ln:nth-child(1)>span", { yPercent: 115 }, { yPercent: 0, duration: 0.5, ease: "power4.out" }, 0.1);
    tl.fromTo("#s6-t .ln:nth-child(2)>span", { yPercent: 115 }, { yPercent: 0, duration: 0.5, ease: "power4.out" }, 1.1);
    tl.fromTo("#s6-card", { y: 110, opacity: 0, scale: 0.95 }, { y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" }, 1.2);
    tl.fromTo("#s6-r2", { scale: 0.96 }, { scale: 1.03, duration: 0.3, ease: "power2.out" }, 1.9);
    tl.fromTo("#s6-chk", { strokeDasharray: 40, strokeDashoffset: 40 }, { strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }, 2.0);""")

print("wrote", sorted(p.name for p in OUT.glob("s*.html")))
