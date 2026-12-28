"""İş İngilizcesi Rehberi (Google Docs) için HTML üretir. Kullanım: python3 tools/rehber_doc.py > rehber.html"""
FORM = "https://forms.gle/zCSwwiyneqJRU7QU8"
B = "______"
# (soru, ne görmek istiyorlar, [(etiket, türkçe ipucu, örnek, kalıp)])
DATA = [
("Mülakat", "İpucu: İş ilanından 3-5 anahtar kelime seç ve cevaplarında kullan. İlk görüşmede genelde bu kelimeleri duymak isterler.", [
 ("Can you tell me about yourself?", "Hayat hikayeni değil, bu işe neden uygun olduğunu bir dakikada duymak istiyorlar.", [
  ("Past","geçmiş","I studied industrial engineering, and I started my career as a business analyst at a logistics company.",f"I studied {B}, and I started my career as {B} at {B}."),
  ("Present","şimdi","For the last four years, I've been working as a project manager at a software company. I lead a team of six people. What I enjoy most is making clear plans for difficult problems.",f"For the last {B} years, I've been working as {B}. I'm responsible for {B}. What I enjoy most is {B}."),
  ("Future","gelecek","Now I want to work on bigger, international projects. That's why this role is a great next step for me.",f"Now I want to {B}. That's why this role is a great next step for me."),
 ]),
 ("Tell me about a mistake you made.", "Hatanı kabul edip ondan ders çıkarabiliyor musun? Her adıma 1-2 cümle yeter.", [
  ("Situation","durum","In my first year as a project manager, I promised a client a date without checking with my team.",f"In my first year as {B}, I {B}."),
  ("Task","görevin","When I saw the date was impossible, I had to fix it fast.",f"When I saw {B}, I had to {B}."),
  ("Action","ne yaptın","I told the client the truth the same day, apologized, and gave them a new, realistic plan.",f"I told {B}, and I {B}."),
  ("Result","sonuç ve ders","They liked that I was honest, and they're still our client. Now I never give a date before I talk to my team.",f"In the end, {B}. Now I never {B} before I {B}."),
 ]),
]),
("Toplantı", None, [
 ("What exactly is your team working on?", "İşin içinde olmayan birine yaptığın işi basitçe anlatabiliyor musun?", [
  ("What","ne yapıyorsunuz","We're building a new delivery tracking feature for our app.",f"We're building {B}. / We're working on {B}."),
  ("Why","hangi sorun için","The problem is that customers often call us to ask where their order is.",f"The problem is that {B}."),
  ("How","nasıl çalışıyor","Basically, the app shows the courier on a map and sends a message ten minutes before delivery.",f"Basically, it {B}."),
  ("Result","beklenen sonuç","We expect it to reduce customer calls by about thirty percent.",f"We expect it to {B}."),
 ]),
 ("Do you know how much this will cost?", "Cevabı bilmediğinde donup kalmamak için: zaman kazan, bildiğini söyle, sonra dön. Bu yapı her zor soruda işe yarar.", [
  ("Buy time","zaman kazan","Good question. Let me think about that for a second.","Good question. Let me think about that for a second."),
  ("What you know","bildiğini söyle","What I can tell you now is that we need two people for one month.",f"What I can tell you now is that {B}."),
  ("Follow up","sonra dön","I don't want to give you the wrong number, so I'll check and get back to you by Thursday.",f"I don't want to give you the wrong {B}, so I'll check and get back to you by {B}."),
 ]),
]),
("Sunum", None, [
 ("Sunumu açmak", "İlk 30 saniyede dinleyiciye seni neden dinlemesi gerektiğini söyle.", [
  ("Topic","konu","Good morning, everyone. Today I'm going to talk about our new delivery tracking feature.",f"Good morning, everyone. Today I'm going to talk about {B}."),
  ("Why it matters","onlara faydası","This matters for you because it will reduce the calls to your customer service team.",f"This matters for you because {B}."),
  ("Plan","sunumun planı","First, I'll show you the problem, then our solution, and finally the results from our test.",f"First, I'll show you {B}, then {B}, and finally {B}."),
 ]),
 ("Tell us about your product.", "Ürününü ya da işini özellikleriyle değil, çözdüğü sorunla anlat.", [
  ("Problem","sorun","Right now, many of our customers have a problem: they don't know when their order will arrive.",f"Right now, many {B} have a problem: they {B}."),
  ("Solution","çözüm","So we built a simple tracking screen inside the app.",f"So we built {B}."),
  ("How it works","nasıl çalışıyor","You open your order, you see the courier on the map, and you get a message ten minutes before delivery.",f"You {B}, you {B}, and you {B}."),
  ("Benefit","kazanç","As a result, customers feel more relaxed, and our team gets fewer calls.",f"As a result, {B}."),
 ]),
]),
]
F="font-family:Poppins;color:#0A1226;"
P=f'style="{F}font-size:11pt;line-height:1.4;margin:0 0 8pt 0"'
def h(l,t,s): return f'<h{l} style="{F}font-size:{s}pt;margin:{"24" if l==1 else "18" if l==2 else "12"}pt 0 6pt 0"><b>{t}</b></h{l}>'
def lab(a,b): return f'<b>{a}</b> <span style="color:#5B6478">({b})</span><br>'
o=['<html><head><meta charset="utf-8"></head><body>',
 f'<h1 style="{F}font-size:24pt;margin:0 0 8pt 0"><b>İş İngilizcesi Rehberi</b></h1>',
 f'<p {P}>Mülakat, toplantı ve sunumda ne söyleyeceğini önceden hazırla. Her birinden 2 örnek var.</p>',
 f'<p {P}>Birebir çalışmak istiyorsan buradan başvur, tanışalım: <a href="{FORM}">1-1 ders formu</a></p>',
 h(2,"Nasıl kullanılır?",15),
 f'<ol><li {P}>Bu dosyanın bir kopyasını oluştur (Dosya &gt; Kopya oluştur), böylece içine yazabilirsin.</li>'
 f'<li {P}>Örnek cevabı oku, sonra boşlukları kendi işine göre doldur.</li>'
 f'<li {P}>Cevabını en az 3 kez <b>sesli</b> söyle. Sonuncusunda metne bakma.</li></ol>']
for sec,tip,qs in DATA:
    o.append(h(1,sec,20))
    if tip:o.append(f'<p {P}>{tip}</p>')
    for q,w,st in qs:
        o.append(h(2,q,15)); o.append(f'<p {P}>{w}</p>')
        o.append(h(3,"Örnek cevap",12))
        o.append('<table style="border-collapse:collapse;width:100%"><tr><td style="background-color:#FAF8F3;border:1pt solid #FAF8F3;border-left:6pt solid #FFD60A;padding:10pt">'
          +''.join(f'<p {P}>{lab(l,t)}{e}</p>' for l,t,e,_ in st)+'</td></tr></table>')
        o.append(h(3,"Senin cevabın",12))
        o+= [f'<p {P}>{lab(l,t)}{k}</p>' for l,t,_,k in st]
o.append('</body></html>')
print('\n'.join(o))
