import csv,json,datetime as dt,re,io
R='https://raw.githubusercontent.com/JohnTobiDev/bwg-cards/main/'
BWG='https://www.amazon.com/dp/B0HW8GBSVV'; GGL='https://www.amazon.com/dp/B0HW9PX48K'; AGI='https://www.amazon.com/dp/B0HXRG8YQX'
AGITAGS='#newyear #christianquotes #devotional #breathprayer #faith #bibleverse #anxietyrelief #prayer #jesus #peace'
bwg={int(r['nr']):r for r in csv.DictReader(open('/mnt/project-files/breathing-with-god/social/posts_1-30.csv'))}
gp=[];gf=[]
for s in ('01-10','11-20','21-30'):
    gp+=list(csv.DictReader(open(f'/mnt/project-files/glory-to-god-in-the-lowest/social/glory_pinterest_{s}.csv')))
    gf+=list(csv.DictReader(open(f'/mnt/project-files/glory-to-god-in-the-lowest/social/glory_facebook_{s}.csv')))
fix=lambda u:u.replace('/claude/project-thread-gkdghs/','/main/')
ac=json.load(open('/tmp/agi/captions.json'))
# pin pools
P_agi=[dict(text=c['text']+' Daily readings for the new year from the 30-day devotional All God Is by John Tobit.' if 'All God Is' not in c['text'] else c['text'],image_url=R+f"agi/pin/{c['n']:02d}.jpg",board_name=c['board'],title=c['title'],alt_text=c['alt'],link=AGI) for c in ac]
P_ggl=[dict(text=r['text'],image_url=fix(r['image_url']),board_name=r['board_name'],title=r['title'],alt_text=r['alt_text'],link=r['link']) for r in gp]
P_bwg=[]
for n in range(20,31):
    r=bwg[n]; P_bwg.append(dict(text=r['pin_beschreibung'],image_url=R+f'pin/{n:02d}.jpg',board_name=r['pinnwand'],title=r['pin_titel'],alt_text='Quote card from Breathing with God: '+r['pin_titel'],link=BWG))
# FB pools
def fbtxt(c,link): return c.replace(' Link in bio.','').rstrip()+'\n\nGet the book: '+link
F_agi=[dict(text=c['text']+'\n\n'+AGITAGS+'\n\nGet the book: '+AGI,image_url=R+f"agi/ig/{c['n']:02d}.jpg") for c in ac]
F_ggl=[dict(text=r['text'],image_url=fix(r['image_url'])) for r in gf]
F_bwg=[dict(text=fbtxt(bwg[n]['caption_instagram_facebook'],BWG),image_url=R+f'ig/{n:02d}.jpg') for n in range(13,31)]
def mix(pools,pattern):
    out=[];idx={k:0 for k in pools}
    for k in pattern:
        if idx[k]<len(pools[k]): out.append((k,pools[k][idx[k]])); idx[k]+=1
    return out
# Pinterest: Jan 2..Feb 25, 20:00, skip Jan 3/5
days=[dt.date(2027,1,2)+dt.timedelta(i) for i in range(55)]
days=[d for d in days if d not in (dt.date(2027,1,3),dt.date(2027,1,5))]
pat=['A','G']*12+['G','G','B']*20
pins=mix({'A':P_agi,'G':P_ggl,'B':P_bwg},pat)
# leftover
used={k:sum(1 for x in pins if x[0]==k) for k in 'AGB'}
print('pins',len(pins),used,'slots',len(days))
pins=pins[:len(days)]
def w(fn,rows,hdr):
    with open(fn,'w',newline='') as f:
        wr=csv.DictWriter(f,hdr,quoting=csv.QUOTE_MINIMAL); wr.writeheader(); [wr.writerow(r) for r in rows]
PH='text,image_url,board_name,tags,posting_time,title,alt_text,link'.split(',')
prow=[]
for d,(k,r) in zip(days,pins): prow.append({**r,'tags':'','posting_time':f'{d} 20:00'})
w('/tmp/bwgc/csv/plan_pinterest_jan-feb.csv',prow,PH)
# FB: Mon/Wed/Fri/Sun 19:00, Jan 13..Feb 28
fd=[dt.date(2027,1,13)+dt.timedelta(i) for i in range(47)]
fd=[d for d in fd if d.weekday() in (0,2,4,6)]
fpat=['A','G','B','G']*3+['G','B','G','A']*6
fb=mix({'A':F_agi,'G':F_ggl,'B':F_bwg},fpat)[:len(fd)]
print('fb',len(fb),{k:sum(1 for x in fb if x[0]==k) for k in 'AGB'},'slots',len(fd))
w('/tmp/bwgc/csv/plan_facebook_jan-feb.csv',[{**r,'tags':'','posting_time':f'{d} 19:00'} for d,(k,r) in zip(fd,fb)],'text,image_url,tags,posting_time'.split(','))
for d,(k,r) in list(zip(days,pins))[:6]+list(zip(fd,fb))[:6]: print(d,k,r['image_url'][-16:])
