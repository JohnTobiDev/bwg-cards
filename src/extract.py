import re, json
t=open('/mnt/project-files/breathing-with-god/Breathing-with-God_Manuskript_EN.md').read()
days=re.split(r'\n### Day ',t)[1:]
out=[]
for d in days:
    head=d.split('\n',1)[0]
    m=re.match(r'(\d+) · (.*?) \(Practice',head); n,title=int(m.group(1)),m.group(2)
    verse=re.search(r'\n> (.*?)\n',d).group(1)
    vm=re.match(r'(.*) \(([^)]*)\)$',verse)
    mi=re.search(r'\*\*Breathe in:\*\* (.*)',d); mo=re.search(r'\*\*Breathe out:\*\* (.*)',d)
    bi=mi.group(1).strip() if mi else ''; bo=mo.group(1).strip() if mo else ''
    body=d.split('**A voice')[0]
    paras=[p.strip() for p in body.split('\n\n')[1:] if p.strip() and not p.startswith('>')]
    cands=[p for p in paras if 6<=len(p.split())<=28 and not p.startswith('**')]
    out.append(dict(day=n,title=title,verse=vm.group(1) if vm else verse,ref=vm.group(2) if vm else '',inhale=bi,exhale=bo,quotes=cands))
json.dump(out,open('/tmp/social/days.json','w'),indent=1,ensure_ascii=False)
for o in out:
    print(o['day'],o['title'],'|',o['inhale'],o['exhale'])
    for q in o['quotes']: print('   -',q)
