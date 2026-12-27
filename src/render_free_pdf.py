# Renders the "free PDF" Instagram card. Usage: python3 render_free_pdf.py FONTDIR OUT.jpg
import sys,os
import subprocess
fd,out=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]); here=os.path.dirname(os.path.abspath(__file__))
C=f'file://{fd}/fontsource-cormorant-garamond-5.3.1/package/files/cormorant-garamond-latin-'
G=f'file://{fd}/fontsource-eb-garamond-5.3.1/package/files/eb-garamond-latin-'
h=f'''<meta charset=utf-8><style>
@font-face{{font-family:Corm;font-weight:300;src:url({C}300-normal.woff2)}}
@font-face{{font-family:Corm;font-style:italic;src:url({C}400-italic.woff2)}}
@font-face{{font-family:EBG;src:url({G}400-normal.woff2)}}
body{{margin:0;width:1080px;height:1350px;background:#f5f3f1;color:#4b3a4f;position:relative;font-family:EBG;text-align:center}}
.fr{{position:absolute;inset:36px;border:1.5px solid #d9c9a8}}
.il{{position:absolute;top:80px;left:0;right:0}} .il img{{height:170px;opacity:.95}}
.mid{{position:absolute;left:120px;right:120px;top:290px;height:830px;display:flex;flex-direction:column;justify-content:center}}
.lab{{font-size:28px;letter-spacing:6px;text-transform:uppercase;color:#b8893a}}
.q{{font-family:Corm;font-style:italic;font-size:92px;line-height:1.14;margin:34px 0 44px;text-wrap:balance}}
.p{{font-size:38px;line-height:1.4}}
.ft{{position:absolute;bottom:90px;left:0;right:0}} .t{{font-family:Corm;font-size:40px;font-weight:300}} .t i{{color:#b8893a}}
.s{{font-size:22px;letter-spacing:4px;text-transform:uppercase;margin-top:6px;opacity:.75}}
</style><div class=fr></div><div class=il><img src="file://{here}/illu.png"></div>
<div class=mid><div class=lab>Free PDF · 10 pages</div><div class=q>7 breath prayers for nights when you can’t sleep</div>
<div class=p>Send me a message and you’ll get the link.<br>You sign up with your email.</div></div>
<div class=ft><div class=t>Breathing <i>with God</i></div><div class=s>John Tobit · 40-day breath prayer devotional</div></div>'''
p='/tmp/_card.html'; open(p,'w').write(h)
png=out[:-3]+'png'
subprocess.run(['/opt/pw-browsers/chromium','--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--window-size=1080,1350','--virtual-time-budget=3000','--screenshot='+png,'file://'+p],check=True)
from PIL import Image
Image.open(png).convert('RGB').save(out,quality=93); os.remove(png)
