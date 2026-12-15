import csv,sys
sys.path.insert(0,'/tmp/social'); from posts import P
lead={
1:"The Bible doesn't begin with order. It begins with a mess, and God's breath hovering over it.",
2:"Six times God says “good.” After making people, for the first time: “very good.”",
3:"A verse for the days when fear talks louder than faith.",
4:"Jesus told an anxious crowd to look at the birds. Try it today: look out the window for one minute.",
5:"A breath prayer for when you're carrying too much.",
6:"Psalm 121 was sung by pilgrims camping under the open sky. Someone keeps watch while you rest.",
7:"Before you did anything, you were dust and breath. Both are held by God.",
8:"Elijah sat under a bush and said he couldn't go on. God sent bread and sleep, not a lecture.",
9:"The Hebrew word behind “be still” means something like: let your hands drop.",
10:"You don't have to know how to pray properly.",
11:"Jesus knew he would raise Lazarus. He wept anyway.",
12:"When fear comes, short sentences help more than long explanations.",
13:"A father once said to Jesus: I believe, and at the same time I don't. Jesus healed his child anyway.",
14:"Written in the middle of the book of Lamentations, in the rubble of Jerusalem.",
15:"For the long nights.",
16:"The son had a speech ready. The father ran before he could say it.",
17:"Jesus never promised a life without weight. He promised company under it.",
18:"Earth that gets tired, and life that God gives.",
19:"A breath prayer for waiting rooms, sleepless nights and slow mornings.",
20:"The risen Jesus kept his scars.",
21:"Three words, and the deep breath they invite.",
22:"Ezekiel saw a valley of dry bones, and then breath came from the four winds.",
23:"The Jesus Prayer: short enough to fit into one breath. People have prayed it for more than a thousand years.",
24:"A branch doesn't strain to bear fruit. It stays connected.",
25:"After the resurrection, Jesus made breakfast for his tired friends.",
26:"The last words of Jesus on the cross were a prayer from childhood.",
27:"Faith is not a solo breathing exercise.",
28:"The last line of the Psalms, and an invitation for anyone who is still breathing.",
29:"Blessed are the peace-makers. Making takes work.",
30:"Isaiah didn't wait until he felt qualified.",
}
how={"P":"Breathe in slowly through your nose with the first line. Breathe out a little longer with the second. Repeat for two minutes.",
     "Q":"","V":""}
cta="From “Breathing with God”, a 40-day breath prayer devotional by John Tobit. Link in bio."
tags_ig="#breathprayer #christianmeditation #devotional #christianquotes #biblejournaling #prayer #anxietyrelief #faith #lent #holyspirit"
board={"P":"Breath Prayers","V":"Bible Verses about Breath and Spirit","Q":"Christian Meditation for Anxiety"}
lent={8,9,13,15,16,26}
w=csv.writer(open('/mnt/project-files/breathing-with-god/social/posts_1-30.csv','w',newline=''))
w.writerow(["nr","typ","bild_ig","bild_pin","caption_instagram_facebook","pin_titel","pin_beschreibung","pinnwand"])
for i,(t,day,a,b,ref) in enumerate(P,1):
    body=f"{a} / {b}" if t=="P" else a
    cap="\n\n".join(x for x in [lead[i],how[t],f"({ref}, BSB)" if t=="V" else "",cta,tags_ig] if x)
    pt={"P":f"Breath Prayer: {a.strip(' …')} ({ref})","V":f"{ref}: Bible Verse about God's Breath","Q":f"Christian Quote for Anxious Days ({ref})"}[t][:100]
    pd=f"{lead[i]} {body} ({ref}). Daily breath prayers and short Christian meditations from the 40-day devotional Breathing with God by John Tobit."[:500]
    bd=board[t]
    if i in lent: bd="Lent Devotional Ideas"
    w.writerow([i,t,f"karten/ig/{i:02d}.jpg",f"karten/pin/{i:02d}.jpg",cap,pt,pd,bd])
print("ok")
