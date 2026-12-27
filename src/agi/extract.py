import re,json
t=open('/mnt/project-files/all-god-is/All-God-Is_Manuskript_EN.md').read()
days=re.split(r'^# Day (\d+): (.+)$',t,flags=re.M)
out=[]
for i in range(1,len(days),3):
    n,title,body=int(days[i]),days[i+1],days[i+2]
    q=re.search(r'((?:^>.*\n)+)',body,re.M).group(1)
    ql=[l[1:].strip() for l in q.splitlines()]
    ref=[l for l in ql if l][-1]; verse=' '.join(l for l in ql[:-1] if l).strip()
    sc=re.search(r'### The Still Center\s+(.+?)\s+</div>',body,re.S).group(1).strip().replace('\n',' ')
    bi=re.search(r'Breathe in</span> <span class="w">(.+?)</span>',body,re.S).group(1).replace('\n',' ')
    bo=re.search(r'Breathe out</span> <span class="w">(.+?)</span>',body,re.S).group(1).replace('\n',' ')
    out.append(dict(n=n,title=title,verse=verse,ref=ref,still=sc,bin=bi,bout=bo))
json.dump(out,open('/tmp/agi/days.json','w'),indent=1,ensure_ascii=False)
for d in out: print(d['n'],d['title'],'|',d['ref'],len(d['verse']),'|',d['still'][:70],'|',d['bin'],'/',d['bout'])
