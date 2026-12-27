import sys,subprocess,html,os
sys.path.insert(0,'/tmp/agi'); from posts_agi import A
OUT='/mnt/project-files/all-god-is/social/karten'
FMT={'ig':(1080,1350),'pin':(1000,1500)}
BG='#f4f3f1'
def card(t,a,b,ref,W,H):
    e=html.escape; pin=H>1400
    if t=='P':
        body=f'<div class=lab>Breathe in</div><div class=pr>{e(a)}</div><div class=lab>Breathe out</div><div class=pr>{e(b)}</div>'
    else:
        n=len(a); fs=88 if n<60 else 76 if n<95 else 66 if n<130 else 58
        if pin: fs=int(fs*1.02)
        body=f'<div class=q style="font-size:{fs}px">{e(a)}</div>'
    mh=H-(760 if pin else 580)
    return f'''<html><head><meta charset=utf-8><link rel=stylesheet href=/tmp/social/fonts.css><style>
@page{{size:{W}px {H}px;margin:0}}
body{{margin:0;width:{W}px;height:{H}px;background:{BG};color:#4b3a4f;position:relative;font-family:EBG}}
.fr{{position:absolute;inset:36px;border:1.5px solid #d9c9a8}}
.il{{position:absolute;top:{100 if pin else 70}px;left:0;right:0;text-align:center}}
.il img{{height:{250 if pin else 190}px}}
.mid{{position:absolute;left:120px;top:{420 if pin else 320}px;width:{W-240}px;text-align:center;border-collapse:collapse}}
.q{{font-family:Corm;font-style:italic;font-weight:400;line-height:1.22}}
.pr{{font-family:Corm;font-style:italic;font-size:80px;line-height:1.15;margin:6px 0 34px}}
.lab{{font-size:24px;letter-spacing:6px;text-transform:uppercase;color:#b8893a}}
.ref{{margin-top:34px;font-size:28px;letter-spacing:4px;text-transform:uppercase;color:#b8893a}}
.ft{{position:absolute;bottom:{110 if pin else 90}px;left:0;right:0;text-align:center}}
.t{{font-family:Corm;font-size:44px;font-weight:400}} .t b{{color:#b8893a;font-weight:400}}
.s{{font-size:22px;letter-spacing:4px;text-transform:uppercase;margin-top:6px;opacity:.75}}
</style></head><body><div class=fr></div><div class=il><img src=/tmp/agi/glow.png></div>
<table class=mid><tr><td style="height:{mh}px;vertical-align:middle;padding:0">{body}<div class=ref>{e(ref)}</div></td></tr></table>
<div class=ft><div class=t><b>A</b>ll <b>G</b>od <b>I</b>s</div><div class=s>John Tobit · 30-day new year devotional</div></div></body></html>'''
os.makedirs('/tmp/agi/cards',exist_ok=True)
for i,(t,day,a,b,ref) in enumerate(A,1):
    for k,(W,H) in FMT.items():
        h=f'/tmp/agi/cards/{i:02d}_{k}.html'; open(h,'w').write(card(t,a,b,ref,W,H))
        pdf=h[:-4]+'pdf'; subprocess.run(['weasyprint','-q',h,pdf],check=True)
        os.makedirs(f'{OUT}/{k}',exist_ok=True)
        subprocess.run(['pdftoppm','-r','96','-jpeg','-jpegopt','quality=92','-singlefile',pdf,f'{OUT}/{k}/{i:02d}'],check=True)
print('done')
