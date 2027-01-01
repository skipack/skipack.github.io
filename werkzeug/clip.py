# -*- coding: utf-8 -*-
"""Baut das Werbevideo in einer Sprache und einem Format.
   Aufruf: clip.py <scratchpad> <sprache: de|en> <format: hochkant|feed|quadrat>"""
import math, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg

SC = pathlib.Path(sys.argv[1]); SPRACHE = sys.argv[2]; FORMAT = sys.argv[3]
SZ = SC / ("szenen" if SPRACHE == "de" else "szenen_en")

FORMATE = {
 "hochkant": dict(B=1080,H=1920,lage="oben", tel_h=1420,tel_y=366,tel_x=None,txt_x=None,
                  f_titel=86,f_eye=30,f_zeile=58,za=72,f_mittel=52,f_klein=38,
                  sym_t=360,sym_e=330,rahmen=(16,42,34,26,80,40,54),suffix="vertical"),
 "feed":     dict(B=1080,H=1350,lage="oben", tel_h=870, tel_y=352,tel_x=None,txt_x=None,
                  f_titel=72,f_eye=28,f_zeile=50,za=64,f_mittel=42,f_klein=32,
                  sym_t=260,sym_e=250,rahmen=(12,32,26,22,70,35,48),suffix="feed"),
 "quadrat":  dict(B=1080,H=1080,lage="seite",tel_h=880, tel_y=46, tel_x=74, txt_x=600,
                  f_titel=64,f_eye=28,f_zeile=46,za=62,f_mittel=42,f_klein=32,
                  sym_t=210,sym_e=200,rahmen=(12,32,26,22,70,35,48),suffix="square"),
}
C = FORMATE[FORMAT]; B,H,FPS = C["B"],C["H"],30

# Kein Vorspann mehr. Das Video beginnt in der App: erst die leere Liste mit
# der Frage, dann - noch vor der zweiten Sekunde - dieselbe Liste abgehakt.
# Wer hinsieht, sieht etwas geschehen, statt auf ein Standbild mit Logo zu
# schauen. Die Marke steht am Schluss, wo sie niemanden vertreibt.
# Je Eintrag: (Szene, Augenbraue, Zeilen, Dauer in Sekunden)
TEXTE = {
 "de": dict(ende=["kostenlos · ohne Konto · 10 Sprachen","funktioniert auch ohne Empfang"],
            endeDauer=2.4,
            szenen=[(2,None,            ["Wieder was","vergessen?"],                        1.2),
                    (3,"Jeder für sich",["Jeder stellt sich seine","eigene Liste zusammen"], 2.0),
                    (4,"425 Gebiete",   ["Land, Region, Gebiet —","in den ganzen Alpen"],    1.5),
                    (5,"425 Gebiete",   ["Land, Region, Gebiet —","in den ganzen Alpen"],    1.5),
                    (6,"Wetter",        ["Schneehöhe, Nullgrad-","grenze, Vorhersage"],      2.5),
                    (7,"Anfahrt",       ["Fahrzeit — und Schnee","auf der Straße"],          2.7),
                    (8,"Zehn Sprachen", ["Kostenlos. Ohne Konto.","Ohne Werbung."],          1.9)]),
 "en": dict(ende=["free · no account · 10 languages","works without reception"],
            endeDauer=2.4,
            szenen=[(2,None,            ["Forgot","something?"],                        1.2),
                    (3,"One list each", ["Everyone builds their","own list"],            2.0),
                    (4,"425 resorts",   ["Country, region, resort —","across the Alps"], 1.5),
                    (5,"425 resorts",   ["Country, region, resort —","across the Alps"], 1.5),
                    (6,"Weather",       ["Snow depth, freezing","level, forecast"],      2.5),
                    (7,"Getting there", ["Driving time — and","snow on the road"],       2.7),
                    (8,"Ten languages", ["Free. No account.","No ads."],                 1.9)]),
}
T = TEXTE[SPRACHE]
SEITE_BREIT = 440   # 1080 - txt_x(600) - Rand(40)

AUS = SC / f"fr_{SPRACHE}_{FORMAT}"; AUS.mkdir(exist_ok=True)
for a in AUS.glob("*.jpg"): a.unlink()
GO,GU = (231,239,248),(205,222,238); INK,DIM,GOLD = (29,50,70),(107,128,152),(156,108,24)
S = "/System/Library/Fonts/Supplemental/"
def sf(p,g):
    for q in p:
        try: return ImageFont.truetype(q,g)
        except Exception: pass
    return ImageFont.load_default()
F_T=sf([S+"Georgia Bold.ttf",S+"Arial Bold.ttf"],C["f_titel"]); F_Z=sf([S+"Arial Bold.ttf"],C["f_zeile"])
F_M=sf([S+"Arial Bold.ttf"],C["f_mittel"]); F_K=sf([S+"Arial.ttf"],C["f_klein"]); F_E=sf([S+"Arial Bold.ttf"],C["f_eye"])

def hg():
    g=Image.new("RGB",(1,H)); d=ImageDraw.Draw(g)
    for y in range(H):
        f=y/H; d.point((0,y),tuple(int(GO[i]+(GU[i]-GO[i])*f) for i in range(3)))
    return g.resize((B,H))
HG=hg()
def re_(img,r):
    m=Image.new("L",img.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,img.size[0]-1,img.size[1]-1],radius=r,fill=255)
    a=Image.new("RGBA",img.size); a.paste(img,(0,0)); a.putalpha(m); return a
CA={}
def tel(nr,sk):
    k=(nr,round(sk,3))
    if k in CA: return CA[k]
    rb,rr,ri,bl,pad,sx,sy = C["rahmen"]
    roh=Image.open(SZ/f"szene{nr}.jpg").convert("RGB")
    h=int(C["tel_h"]*sk); b=int(roh.width*h/roh.height)
    s=re_(roh.resize((b,h),Image.LANCZOS),ri)
    ra=re_(Image.new("RGB",(b+rb,h+rb),(255,255,255)),rr); ra.alpha_composite(s,(rb//2,rb//2))
    sch=Image.new("RGBA",(ra.width+pad,ra.height+pad),(0,0,0,0))
    sh=Image.new("RGBA",ra.size,(29,50,70,70)); sh.putalpha(ra.split()[3].point(lambda v:int(v*0.4)))
    sch.alpha_composite(sh,(sx,sy)); sch=sch.filter(ImageFilter.GaussianBlur(bl))
    sch.alpha_composite(ra,(sx,sx))
    if len(CA)>90: CA.clear()
    CA[k]=sch; return sch
def umbrich(zeilen, f, breite, zeichner):
    """Bricht die Bildunterschrift auf die verfügbare Breite um.
       Im Quadrat steht der Text in einer schmalen Spalte neben dem Telefon;
       ohne Umbruch lief „Land, Region, Gebiet —“ über den Rand hinaus."""
    # Zeilen zusammenziehen. Endet eine auf einen Trennstrich, gehört das
    # nächste Wort direkt daran - sonst stünde da „Nullgrad- grenze“.
    ganz = ""
    for z in zeilen:
        z = z.rstrip(" —").strip()
        if ganz.endswith("-"): ganz = ganz[:-1] + z
        elif ganz: ganz += " " + z
        else: ganz = z
    worte = ganz.split()
    raus, lauf = [], ""
    for w in worte:
        probe = (lauf + " " + w).strip()
        if lauf and zeichner.textlength(probe, font=f) > breite:
            raus.append(lauf); lauf = w
        else:
            lauf = probe
    if lauf: raus.append(lauf)
    return raus

def mi(d,y,t,f,c,br=None,x0=0):
    bb=d.textbbox((0,0),t,font=f); d.text((x0+((br or B)-(bb[2]-bb[0]))//2-bb[0],y),t,font=f,fill=c)
def ende(t,dau):
    b=HG.copy(); d=ImageDraw.Draw(b); g=C["sym_e"]
    sy=re_(Image.open(SC/"logo"/"skipack-icon-1024.png").convert("RGB").resize((g,g),Image.LANCZOS),int(g*0.23))
    y0=int(H*0.17); b.paste(sy,((B-g)//2,y0),sy); y=y0+g+int(H*0.05)
    mi(d,y,"SkiPack",F_T,INK); y+=int(F_T.size*1.35)
    mi(d,y,"A L P S",F_E,GOLD); y+=int(H*0.055)
    mi(d,y,"skipack.github.io",F_M,GOLD); y+=int(H*0.052)
    for z in T["ende"]: mi(d,y,z,F_K,DIM); y+=int(F_K.size*1.25)
    return b
def szene(nr,eye,zeilen,t,dau):
    b=HG.copy(); d=ImageDraw.Draw(b); sk=1.0+0.04*(t/dau)
    te=tel(nr,sk); gr=tel(nr,1.0)
    if C["lage"]=="seite":
        b.paste(te,(C["tel_x"]-(te.width-gr.width)//2, C["tel_y"]-(te.height-gr.height)//2),te)
        zz=umbrich(zeilen,F_Z,SEITE_BREIT,d)
        hgt=len(zz)*C["za"]+(C["f_eye"]+26 if eye else 0); ty=(H-hgt)//2; tx=C["txt_x"]
        if eye: d.text((tx,ty),eye.upper(),font=F_E,fill=GOLD); ty+=C["f_eye"]+26
        for z in zz: d.text((tx,ty),z,font=F_Z,fill=INK); ty+=C["za"]
    else:
        b.paste(te,((B-te.width)//2, C["tel_y"]-(te.height-gr.height)//2),te)
        ty=70 if H<1500 else 104
        if eye: mi(d,ty,eye.upper(),F_E,GOLD); ty+=C["f_eye"]+26
        for z in zeilen: mi(d,ty,z,F_Z,INK); ty+=C["za"]
    return b
PLAN=[("s",(nr,eye,z),dau) for nr,eye,z,dau in T["szenen"]]+[("e",None,T["endeDauer"])]
# Der erste Schnitt sitzt dort, wo bisher abgesprungen wurde. Dort wird hart
# geschnitten: die Liste ist auf beiden Seiten dieselbe, also liest sich der
# Sprung als "jemand hat gerade abgehakt". Eine Blende würde ihn verschmieren
# und obendrein beide Bildunterschriften übereinanderlegen.
def blende(i): return 0.0 if i==1 else 0.32
def rend(i,t):
    a,dat,dau=PLAN[i]
    if a=="e": return ende(t,dau)
    nr,eye,z=dat; return szene(nr,eye,z,t,dau)
gr=[]; s=0.0
for a,b_,dd in PLAN: gr.append((s,s+dd)); s+=dd
ges=s; n=0
for k in range(int(ges*FPS)):
    z=k/FPS; i=max(j for j,(a,b_) in enumerate(gr) if z>=a-1e-6); a,b_=gr[i]; lo=z-a
    bild=rend(i,lo)
    bl=blende(i)
    if i>0 and lo<bl: bild=Image.blend(rend(i-1,PLAN[i-1][2]),bild,lo/bl)
    bild.save(AUS/f"k{n:05d}.jpg",quality=93); n+=1
exe=imageio_ffmpeg.get_ffmpeg_exe()
name = f"skipack-{C['suffix']}-en.mp4" if SPRACHE=="en" else f"skipack-{C['suffix']}.mp4"
ziel=pathlib.Path("/Users/dieterminarik/Ski Checkliste/video")/name
tmp = ziel.with_suffix(".tmp.mp4")
subprocess.run([exe,"-y","-framerate",str(FPS),"-i",str(AUS/"k%05d.jpg"),"-c:v","libx264",
  "-preset","slow","-crf","20","-pix_fmt","yuv420p","-movflags","+faststart",
  "-vf",f"scale={B}:{H}",str(tmp)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
subprocess.run([exe,"-y","-i",str(tmp),"-f","lavfi","-i","anullsrc=channel_layout=stereo:sample_rate=44100",
  "-shortest","-c:v","copy","-c:a","aac","-b:a","96k","-movflags","+faststart",str(ziel)],
  check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
tmp.unlink()
print(f"  {ziel.name}  {B}x{H}  {ges:.1f}s  {ziel.stat().st_size/1e6:.1f} MB")
