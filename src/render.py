import sys,subprocess,html,os
sys.path.insert(0,'/tmp/social'); from posts import P
OUT='/mnt/project-files/breathing-with-god/social/karten'
FMT={'ig':(1080,1350),'pin':(1000,1500)}
def card(t,day,a,b,ref,W,H):
    e=html.escape
    pin=H>1400
    if t=='P':
        body=f'''<div class=lab>Breathe in</div><div class=pr>{e(a)}</div>
<div class=lab>Breathe out</div><div class=pr>{e(b)}</div>'''
        kicker='A breath prayer'
    else:
        n=len(a); fs=88 if n<60 else 76 if n<95 else 66 if n<130 else 60
        if pin: fs=int(fs*1.02)
        body=f'<div class=q style="font-size:{fs}px">{e(a)}</div>'
        kicker='' if t=='Q' else ''
    return f'''<html><head><meta charset=utf-8><link rel=stylesheet href=/tmp/social/fonts.css><style>
@page{{size:{W}px {H}px;margin:0}}
body{{margin:0;width:{W}px;height:{H}px;background:#f5f3f1;color:#4b3a4f;position:relative;font-family:EBG}}
.fr{{position:absolute;inset:36px;border:1.5px solid #d9c9a8}}
.il{{position:absolute;top:{110 if pin else 80}px;left:0;right:0;text-align:center}}
.il img{{height:{230 if pin else 170}px;opacity:.95}}
.mid{{position:absolute;left:120px;top:{400 if pin else 300}px;height:{H-(730 if pin else 550)}px;display:table;width:{W-240}px;text-align:center}} .cell{{display:table-cell;vertical-align:middle}}
.q{{font-family:Corm;font-style:italic;font-weight:400;line-height:1.22}}
.pr{{font-family:Corm;font-style:italic;font-size:80px;line-height:1.15;margin:6px 0 34px}}
.lab{{font-size:24px;letter-spacing:6px;text-transform:uppercase;color:#b8893a}}
.ref{{margin-top:34px;font-size:28px;letter-spacing:4px;text-transform:uppercase;color:#b8893a}}
.ft{{position:absolute;bottom:{110 if pin else 90}px;left:0;right:0;text-align:center}}
.t{{font-family:Corm;font-size:40px;font-weight:300}} .t i{{color:#b8893a}}
.s{{font-size:22px;letter-spacing:4px;text-transform:uppercase;margin-top:6px;opacity:.75}}
</style></head><body><div class=fr></div><div class=il><img src=/tmp/social/illu.png></div>
<table class=mid style="border-collapse:collapse"><tr><td class=cell style="height:{H-(730 if pin else 550)}px;padding:0">{body}<div class=ref>{e(ref)}</div></td></tr></table>
<div class=ft><div class=t>Breathing <i>with God</i></div><div class=s>John Tobit · 40-day breath prayer devotional</div></div></body></html>'''
os.makedirs(OUT,exist_ok=True)
only=sys.argv[1:] 
for i,(t,day,a,b,ref) in enumerate(P,1):
    if only and str(i) not in only: continue
    for k,(W,H) in FMT.items():
        h=f'/tmp/social/cards/{i:02d}_{k}.html'; open(h,'w').write(card(t,day,a,b,ref,W,H))
        pdf=h[:-4]+'pdf'
        subprocess.run(['weasyprint','-q',h,pdf],check=True)
        o=f'{OUT}/{k}/{i:02d}'; os.makedirs(f'{OUT}/{k}',exist_ok=True)
        subprocess.run(['pdftoppm','-r','96','-jpeg','-jpegopt','quality=92','-singlefile',pdf,o],check=True)
print('done')
