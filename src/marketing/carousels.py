# Karussells 1080x1350 (Instagram/Facebook). Aufruf: python3 carousels.py
import os,html,subprocess
W,H=1080,1350; OUT='/mnt/project-files/marketing/karussells'; TMP='/tmp/car'; os.makedirs(TMP,exist_ok=True)
R='/mnt/project-files/marketing/reels/src'
FONTS=open('/home/user/bwg-cards/src/fonts.css').read().split('body{')[0]
BOOK={'bwg':('Breathing <i>with God</i>','John Tobit · 40-day breath prayer devotional',f'{R}/illu_bwg.png',150),
      'glory':('Glory to God <i>in the Lowest</i>','John Tobit · 40-day Lenten devotional',f'{R}/illu_glory.png',170)}
e=html.escape
C={
'bwg_einschlafen':('bwg',[
 ('title','5 breath prayers','for when you can’t sleep','Swipe, then try one tonight →'),
 ('P','You keep watch …','… I can sleep.','Psalm 121:4','Breathe in for five seconds, out for five. You’re allowed to fall asleep in the middle.'),
 ('P','I come to you …','… and set it down.','Matthew 11:28','Let your shoulders drop a little more with every out-breath.'),
 ('P','Do not fear …','… I will hold you.','Isaiah 41:10','Cross your arms over your chest and let them rest there.'),
 ('P','Father …','… into your hands.','Luke 23:46','Make the out-breath slow, six to eight seconds. Don’t hold your breath.'),
 ('P','I wait for you …','… the morning is coming.','Psalm 130:5','If the words are too much, just say “morning” as you breathe out.'),
 ('end','Save this for tonight.','Know someone who lies awake? Send it to them.','From the 40-day devotional <i>Breathing with God</i>. On Amazon.')]),
'bwg_anleitung':('bwg',[
 ('title','How to pray','a breath prayer','A very old way to pray. It takes two minutes →'),
 ('step','1','Take a short line from the Bible','Split it in two. “Be still … and know that I am God.” Two halves, a few words each.'),
 ('step','2','Breathe in with the first half','Through your nose, about four seconds. Say it silently: <i>I let go …</i>'),
 ('step','3','Breathe out with the second half','A little longer than the in-breath: <i>… you are God.</i>'),
 ('step','4','Repeat for two or three minutes','When your mind wanders, come back to the words. Nobody is counting.'),
 ('step','5','Stop if it doesn’t feel right','Never hold your breath or breathe fast. If you get dizzy, breathe normally.'),
 ('end','Save this for later.','Share it with someone who finds prayer hard right now.','40 breath prayers, one for each day: <i>Breathing with God</i>. On Amazon.')]),
'glory_kreuz':('glory',[
 ('title','The theology of the cross','in five sentences','Martin Luther, 1518 and after →'),
 ('Q','A theologian of glory calls evil good and good evil. A theologian of the cross calls the thing what it is.','Martin Luther, 1518'),
 ('Q','The love of God does not find, but creates, what is pleasing to it.','Martin Luther, 1518'),
 ('Q','Whatever your heart clings to and relies on, that is really your God.','Martin Luther'),
 ('Q','At the same time righteous and a sinner.','Martin Luther'),
 ('Q','We are beggars. This is true.','Martin Luther’s last written words'),
 ('end','Which one stays with you?','Save it for Lent, or send it to someone who reads Luther with you.','A 40-day Lenten devotional with Martin Luther: <i>Glory to God in the Lowest</i>. On Amazon.')]),
'glory_fastenzeit':('glory',[
 ('title','5 breath prayers','for Lent','From Ash Wednesday to Good Friday →'),
 ('P','I am dust …','… and you hold me.','Genesis 3:19','Ash Wednesday'),
 ('P','God, have mercy …','… on me, a sinner.','Luke 18:13','The tax collector’s prayer'),
 ('P','Father, you run …','… I am coming home.','Luke 15:20','The prodigal son'),
 ('P','Jesus …','… remember me.','Luke 23:42','The thief on the cross'),
 ('P','My God, my God …','… it is finished.','John 19:30','Good Friday'),
 ('end','Save this for Lent.','Ash Wednesday is February 10, 2027.','Forty days with Martin Luther: <i>Glory to God in the Lowest</i>. On Amazon.')]),
}
def slide(book,s,i,n):
    title,sub,illu,ih=BOOK[book]; k=s[0]
    if k=='title': body=f'<div class=h1>{e(s[1])}<br><i>{e(s[2])}</i></div><div class=hint>{e(s[3])}</div>'
    elif k=='P': body=f'<div class=lab>Breathe in</div><div class=pr>{e(s[1])}</div><div class=lab>Breathe out</div><div class=pr>{e(s[2])}</div><div class=ref>{e(s[3])}</div><div class=note>{e(s[4])}</div>'
    elif k=='Q':
        fs=76 if len(s[1])<95 else 64
        body=f'<div class=q style="font-size:{fs}px">{e(s[1])}</div><div class=ref>{e(s[2])}</div>'
    elif k=='step': body=f'<div class=no>{s[1]}</div><div class=h2>{e(s[2])}</div><div class=note>{s[3]}</div>'
    else: body=f'<div class=h2>{e(s[1])}</div><div class=note style="font-size:38px">{e(s[2])}</div><div class=note style="margin-top:60px">{s[3]}</div>'
    return f'''<html><head><meta charset=utf-8><style>{FONTS}
@page{{size:{W}px {H}px;margin:0}}
body{{margin:0;width:{W}px;height:{H}px;background:#f5f3f1;color:#4b3a4f;position:relative;font-family:EBG}}
.fr{{position:absolute;inset:36px;border:1.5px solid #d9c9a8}}
.il{{position:absolute;top:80px;left:0;right:0;text-align:center}} .il img{{height:{ih}px}}
.mid{{position:absolute;left:120px;top:280px;width:{W-240}px;border-collapse:collapse;text-align:center}}
.h1{{font-family:Corm;font-weight:300;font-size:96px;line-height:1.08}} .h1 i,.t i{{color:#b8893a}}
.h2{{font-family:Corm;font-style:italic;font-size:66px;line-height:1.15;margin-bottom:30px}}
.hint{{margin-top:50px;font-size:30px;letter-spacing:1px;opacity:.75}}
.q{{font-family:Corm;font-style:italic;line-height:1.22}}
.pr{{font-family:Corm;font-style:italic;font-size:74px;line-height:1.15;margin:6px 0 30px}}
.lab{{font-size:24px;letter-spacing:6px;text-transform:uppercase;color:#b8893a}}
.ref{{margin-top:24px;font-size:28px;letter-spacing:4px;text-transform:uppercase;color:#b8893a}}
.note{{margin-top:34px;font-size:32px;line-height:1.4}}
.no{{font-family:Corm;font-size:120px;font-weight:300;color:#b8893a;line-height:1}}
.ft{{position:absolute;bottom:80px;left:0;right:0;text-align:center}}
.t{{font-family:Corm;font-size:38px;font-weight:300}} .s{{font-size:21px;letter-spacing:4px;text-transform:uppercase;margin-top:4px;opacity:.75}}
.pg{{position:absolute;top:66px;right:70px;font-size:22px;letter-spacing:3px;opacity:.5}}
</style></head><body><div class=fr></div><div class=il><img src="{illu}"></div><div class=pg>{i}/{n}</div>
<table class=mid><tr><td style="height:{H-560}px;padding:0;vertical-align:middle">{body}</td></tr></table>
<div class=ft><div class=t>{title}</div><div class=s>{e(sub)}</div></div></body></html>'''
for name,(book,slides) in C.items():
    d=f'{OUT}/{name}'; os.makedirs(d,exist_ok=True)
    for i,s in enumerate(slides,1):
        p=f'{TMP}/{name}_{i:02d}'; open(p+'.html','w').write(slide(book,s,i,len(slides)))
        subprocess.run(['weasyprint','-q',p+'.html',p+'.pdf'],check=True)
        subprocess.run(['pdftoppm','-r','96','-jpeg','-jpegopt','quality=92','-singlefile',p+'.pdf',f'{d}/{i:02d}'],check=True)
    print(name,len(slides))
