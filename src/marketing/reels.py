# Reels 1080x1920 aus den Karten-Texten: Atemgebete zum Mitatmen (Kreis wächst beim Einatmen) und Zitate.
# Ton: eigener, synthetischer Klangteppich (keine Lizenzfragen). Aufruf: python3 reels.py [id ...]
import sys,os,html,subprocess,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
S=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,S)
from posts_bwg import P as B; from posts_glory import P as G
OUT='/mnt/project-files/marketing/reels'; TMP='/tmp/reels'; os.makedirs(TMP,exist_ok=True)
W,H,FPS=1080,1920,30
BOOK={'bwg':('Breathing <i>with God</i>','John Tobit · 40-day breath prayer devotional',f'{S}/illu_bwg.png',170),
      'glory':('Glory to God <i>in the Lowest</i>','John Tobit · 40-day Lenten devotional',f'{S}/illu_glory.png',200)}
SEL=[('bwg',5),('bwg',9),('bwg',12),('bwg',19),('bwg',26),('bwg',1),('bwg',6),('bwg',15),
     ('glory',2),('glory',7),('glory',12),('glory',16),('glory',4),('glory',14)]
FONTS=open('/home/user/bwg-cards/src/fonts.css').read().split('body{')[0]
def page(book,t,a,b,ref,show):
    e=html.escape; title,sub,illu,ih=BOOK[book]
    v=lambda k:'' if k in show else 'visibility:hidden'
    if t=='P':
        body=f'''<div class=kick style="{v('k')}">Breathe along</div>
<div style="{v('a')}"><div class=lab>Breathe in</div><div class=pr>{e(a)}</div></div>
<div style="{v('b')}"><div class=lab>Breathe out</div><div class=pr>{e(b)}</div></div>'''
    else:
        n=len(a); fs=92 if n<60 else 80 if n<95 else 70
        body=f'<div class=q style="font-size:{fs}px;{v("a")}">{e(a)}</div>'
    return f'''<html><head><meta charset=utf-8><style>{FONTS}
@page{{size:{W}px {H}px;margin:0}}
body{{margin:0;width:{W}px;height:{H}px;background:#f5f3f1;color:#4b3a4f;position:relative;font-family:EBG}}
.il{{position:absolute;top:250px;left:0;right:0;text-align:center}} .il img{{height:{ih}px}}
.mid{{position:absolute;left:110px;top:520px;width:{W-220}px;border-collapse:collapse;text-align:center}}
.q{{font-family:Corm;font-style:italic;line-height:1.22}}
.pr{{font-family:Corm;font-style:italic;font-size:84px;line-height:1.15;margin:8px 0 40px}}
.lab{{font-size:26px;letter-spacing:6px;text-transform:uppercase;color:#b8893a}}
.kick{{font-size:24px;letter-spacing:6px;text-transform:uppercase;opacity:.6;margin-bottom:46px}}
.ref{{margin-top:30px;font-size:28px;letter-spacing:4px;text-transform:uppercase;color:#b8893a}}
.ft{{position:absolute;top:1390px;left:0;right:0;text-align:center}}
.t{{font-family:Corm;font-size:44px;font-weight:300}} .t i{{color:#b8893a}}
.s{{font-size:22px;letter-spacing:4px;text-transform:uppercase;margin-top:6px;opacity:.75}}
</style></head><body><div class=il><img src="{illu}"></div>
<table class=mid><tr><td style="height:760px;padding:0;vertical-align:middle">{body}<div class=ref style="{v('r')}">{e(ref)}</div></td></tr></table>
<div class=ft><div class=t>{title}</div><div class=s>{e(sub)}</div></div></body></html>'''
def render(name,h):
    p=f'{TMP}/{name}'; open(p+'.html','w').write(h)
    subprocess.run(['weasyprint','-q',p+'.html',p+'.pdf'],check=True)
    subprocess.run(['pdftoppm','-r','96','-png','-singlefile',p+'.pdf',p],check=True)
    im=Image.open(p+'.png').convert('RGB')
    assert im.size==(W,H),im.size
    return np.asarray(im)
BG=np.array([245,243,241],np.float32)
def textlayer(img):  # Text-Deckkraft aus Abstand zum Hintergrund
    d=np.abs(img.astype(np.float32)-BG).max(2); return np.clip(d/120,0,1)[...,None]
CIRC=None
def circle(r):  # weicher Kreis, auf Viertelgröße weichgezeichnet
    s=4; im=Image.new('L',(W//s,H//s),0); cy=940//s
    ImageDraw.Draw(im).ellipse([W//s//2-r//s,cy-r//s,W//s//2+r//s,cy+r//s],fill=255)
    im=im.filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BILINEAR)
    return (np.asarray(im,np.float32)/255)[...,None]
CCOL=np.array([234,224,210],np.float32)
def ease(x): x=min(max(x,0),1); return 0.5-0.5*math.cos(math.pi*x)
def audio(path,dur,breath):
    sr=44100; t=np.arange(int(sr*dur))/sr
    f=[110,164.81,220,277.18]; sig=sum(np.sin(2*np.pi*fr*t)+0.5*np.sin(2*np.pi*fr*1.003*t) for fr in f)
    env=np.ones_like(t)*0.6
    if breath:
        for i,x in enumerate(t):
            pass
        env=np.interp(t,[0,1.5,5.5,11.5,dur],[0.45,0.5,1.0,0.5,0.55])
    fade=np.clip(np.minimum(t/0.8,(dur-t)/1.0),0,1)
    y=(sig/len(f)/1.5*env*fade*0.18*32767).astype(np.int16)
    import wave; w=wave.open(path,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes()); w.close()
def build(book,idx):
    L=B if book=='bwg' else G; t,_,a,b,ref=L[idx-1]; name=f'{book}_{idx:02d}'
    base=render(name+'_0',page(book,t,a,b,ref,set()))
    if t=='P':
        st=[render(name+f'_{k}',page(book,t,a,b,ref,s)) for k,s in ((1,{'k'}),(2,{'k','a'}),(3,{'k','a','b','r'}))]
        dur=12.5; keys=[(0.2,1.0),(1.5,2.3),(5.5,6.3)]  # Einblendzeiten der Stufen
    else:
        st=[render(name+'_1',page(book,t,a,b,ref,{'a'})),render(name+'_2',page(book,t,a,b,ref,{'a','r'}))]
        dur=8.0; keys=[(0.5,2.0),(2.6,3.4)]
    layers=[base]+st; alph=[textlayer(x) for x in layers]
    wav=f'{TMP}/{name}.wav'; audio(wav,dur,t=='P')
    mp4=f'{OUT}/{name}.mp4'
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,
        '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',mp4],stdin=subprocess.PIPE)
    cache={}
    for fi in range(int(dur*FPS)):
        tt=fi/FPS
        if t=='P':
            if tt<1.5: r=300
            elif tt<5.5: r=300+190*ease((tt-1.5)/4)
            elif tt<11.5: r=490-190*ease((tt-5.5)/6)
            else: r=300
            r=int(r)
            if r not in cache: cache[r]=circle(r)
            bg=BG*(1-cache[r])+CCOL*cache[r]
        else:
            bg=BG
        # Stufen überblenden: Bild = Hintergrund + Textlagen
        img=base.astype(np.float32); 
        for (s0,s1),lay in zip(keys,st):
            k=ease((tt-s0)/(s1-s0)); 
            if k>0: img=img*(1-k)+lay.astype(np.float32)*k
        a_=textlayer(img.astype(np.uint8))
        out=bg*(1-a_)+img*a_
        if fi==0 or fi==int(dur*FPS)-1: pass
        ff.stdin.write(np.clip(out,0,255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); print(mp4)
    # Vorschaubild (Endzustand) für Cover/Kontrolle
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(f'{OUT}/{name}_cover.jpg',quality=90)
if __name__=='__main__':
    only=sys.argv[1:]
    for bk,i in SEL:
        if only and f'{bk}_{i:02d}' not in only: continue
        build(bk,i)
