# (type, day, a, b, ref)  Q=verse, S=still center line, P=breath prayer
import json
d={x['n']:x for x in json.load(open('/tmp/agi/days.json'))}
def V(n): return ('Q',n,d[n]['verse'].strip('“”'),'',d[n]['ref'])
def S(n): return ('S',n,d[n]['still'],'','All God Is · Day %d'%n)
def P(n): return ('P',n,d[n]['bin'],d[n]['bout'],d[n]['ref'])
A=[V(1),S(5),P(2),S(3),S(9),P(12),V(6),S(21),P(29),V(25),S(30),V(23)]
