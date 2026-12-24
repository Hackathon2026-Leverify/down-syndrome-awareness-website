import re,base64

N,B,P,Y,G,L,R='#14305e','#2a6fdb','#d6336c','#ffc640','#23805a','#dfeaff','#ffffff'
# ---------- ralli patches (100x100) ----------
def pol(p,f):return f'<polygon points="{p}" fill="{f}"/>'
def tile(k,a,b,c):
    s=f'<rect width="100.5" height="100.5" fill="{a}"/>'
    if k==0:s+=pol('50,4 96,50 50,96 4,50',b)+pol('50,22 78,50 50,78 22,50',c)+pol('50,38 62,50 50,62 38,50',a)
    if k==1:s+=''.join(f'<g transform="rotate({r} 50 50)">'+pol('50,50 50,4 96,4',b)+pol('50,50 50,27 73,27',c)+'</g>' for r in (0,90,180,270))
    if k==2:s+=''.join(f'<g transform="rotate({r} 50 50)"><path d="M50 50C30 34 34 12 50 4C66 12 70 34 50 50Z" fill="{b if r%90==0 else c}"/></g>' for r in (45,135,225,315,0,90,180,270))+f'<circle cx="50" cy="50" r="8" fill="{a}"/>'
    if k==3:s+=''.join(pol(q,b) for q in ('4,4 40,4 4,40','96,4 96,40 60,4','96,96 60,96 96,60','4,96 4,60 40,96'))+pol('50,20 80,50 50,80 20,50',c)+pol('50,36 64,50 50,64 36,50',b)
    if k==4:s+=''.join(f'<g transform="rotate({r} 50 50)">'+pol('50,4 62,38 50,50 38,38',b)+pol('62,38 88,12 50,50',c)+'</g>' for r in (0,90,180,270))
    if k==5:s+=''.join(f'<circle cx="{x}" cy="{y}" r="21" fill="{b}"/><circle cx="{x}" cy="{y}" r="10" fill="{c}"/>' for x,y in((26,26),(74,26),(26,74),(74,74)))+pol('50,36 64,50 50,64 36,50',c)
    return s
SET=[(0,N,Y,P),(1,P,R,Y),(2,R,B,P),(3,Y,N,R),(4,B,R,Y),(5,G,Y,R),(2,Y,P,N),(1,L,N,B),(0,R,P,Y),(3,B,Y,R),(4,N,P,Y),(5,P,Y,N)]
def quilt(cols,rows,s=100,off=0):
    return ''.join(f'<g transform="translate({c*s} {r*s}) scale({s/100})">'+tile(*SET[(c*5+r*7+off)%len(SET)])+'</g>' for r in range(rows) for c in range(cols))
# ---------- icons (48 grid, currentColor) ----------
I={
'new':'<path d="M24 5a9 9 0 0 1 9 9 9 9 0 0 1-3 6.7C37 24 40 30 38 36c-2 5-8 8-14 8s-12-3-14-8c-2-6 1-12 8-15.300A9 9 0 0 1 24 5Z"/><path d="M13 30c8 1 15 5 19 12M37 29c-6 0-11 2-15 6" fill="none" stroke="var(--k)" stroke-width="3" stroke-linecap="round"/><circle cx="24" cy="14" r="5.500" fill="var(--k)"/>',
'know':'<g fill="none" stroke="currentColor" stroke-width="6.500" stroke-linecap="round"><path d="M10 9c5 8 5 22 0 30M24 9c-4 8-4 22 0 30M38 9c-5 8-5 22 0 30"/></g>',
'health':'<path d="M24 43C10 33 4 25 5 16 6 8 17 4 24 13 31 4 42 8 43 16c1 9-5 17-19 27Z"/><path d="M9 24h8l4-7 6 13 4-6h8" fill="none" stroke="var(--k)" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>',
'therapy':'<rect x="4" y="27" width="18" height="17" rx="3"/><rect x="26" y="27" width="18" height="17" rx="3"/><rect x="15" y="6" width="18" height="17" rx="3"/><circle cx="24" cy="14.500" r="4" fill="var(--k)"/><path d="M13 31l5 9H8Z" fill="var(--k)"/><rect x="31" y="32" width="8" height="8" fill="var(--k)"/>',
'home':'<path d="M24 4 3 22l4 4 3-2v19h28V24l3 2 4-4Z"/><path d="M24 38c-7-5-9-8-8-12 1-3 6-4 8 0 2-4 7-3 8 0 1 4-1 7-8 12Z" fill="var(--k)"/>',
'grow':'<path d="M22 44V26C10 27 5 19 5 9c11 0 17 5 19 13C26 13 32 7 43 7c0 12-6 19-17 19v18Z"/>',
'story':'<path d="M4 8h26a4 4 0 0 1 4 4v13a4 4 0 0 1-4 4H16l-8 8v-8H4Z"/><path d="M38 18h2a4 4 0 0 1 4 4v20l-7-6H22a4 4 0 0 1-3-3h13a6 6 0 0 0 6-6Z"/>',
'pk':'<path d="M24 3c10 0 17 7 17 16 0 11-10 18-17 26C17 37 7 30 7 19 7 10 14 3 24 3Z"/><path d="M29 11a9 9 0 1 0 3 12 8 8 0 1 1-3-12Z" fill="var(--k)"/>',
'move':'<circle cx="31" cy="9" r="6"/><path d="M8 41c2-10 5-18 14-22l12 2 8 8-4 4-7-6-4 1 5 7-3 10h-6l2-9-7-6c-3 4-4 8-5 13Z"/>',
'talk':'<path d="M5 6h38v27H25l-11 10V33H5Z"/><path d="M13 16h22M13 24h14" stroke="var(--k)" stroke-width="4" stroke-linecap="round"/>',
'hand':'<path d="M15 44C9 38 5 31 4 25c0-3 4-4 6-1l3 4V10c0-4 6-4 6 0v10l1-14c0-4 6-4 6 0v14l2-11c1-4 6-3 6 1l-2 13 3-6c2-3 6-2 5 2-3 9-4 20-10 25Z"/>'}
def ic(n,c=''):return f'<svg class="i {c}" viewBox="0 0 48 48" fill="currentColor" aria-hidden="true">{I[n]}</svg>'
def t(e,u):return f'<span class="en">{e}</span><span class="ur" lang="ur">{u}</span>'
def strip(o,n=5):
    return f'<svg class="patch" viewBox="0 0 {n*100} 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'+''.join(f'<g transform="translate({c*100} {r*100})">{tile(*o)}</g>' for r in (0,1) for c in range(n))+'</svg>'
prep=t('In preparation','تیاری جاری ہے')
cards=[
('new','#start',(0,Y,N,P),P,'Newly diagnosed','ابھی پتا چلا ہے','The first night, waiting for the report, and what to ask the doctor.','پہلی رات، رپورٹ کا انتظار، اور ڈاکٹر سے کیا پوچھیں۔',0),
('know','#means',(5,L,B,N),B,'Understanding Down syndrome','ڈاؤن سنڈروم کو سمجھیں','What it means for your child, and why it is not your fault.','آپ کے بچے کے لیے اس کا مطلب، اور یہ آپ کا قصور کیوں نہیں۔',0),
('health','#health',(1,P,R,Y),P,'Health and medical care','صحت اور علاج','Checks by age, heart conditions, and when to go to hospital.','عمر کے مطابق معائنے، دل کے امراض، اور ہسپتال کب جائیں۔',0),
('therapy','#therapies',(4,B,R,Y),B,'Therapies and early support','تھراپی اور ابتدائی مدد','Physiotherapy, speech and occupational therapy.','فزیوتھراپی، اسپیچ اور آکوپیشنل تھراپی۔',0),
('home','#athome',(3,Y,N,R),N,'Supporting your child at home','گھر پر بچے کی مدد','Small things that help, built into an ordinary day.','چھوٹی چھوٹی باتیں جو روزمرہ زندگی میں مدد دیتی ہیں۔',0),
('grow','#milestones',(2,'#d9f0e3',G,Y),G,'Growing up','بڑھتا ہوا بچہ','Milestones up to five. School and teenage years are in preparation.','پانچ سال تک کے مراحل۔ اسکول اور نوجوانی کے صفحات تیاری میں ہیں۔',0),
('story','#story',(2,N,P,Y),N,'Family stories','خاندانوں کی کہانیاں','One night, told by two people: a mother and a father.','ایک رات، دو لوگوں کی زبانی: ماں اور باپ۔',0),
('pk','#help',(0,G,R,Y),G,'Help in Pakistan','پاکستان میں مدد','Organisations, schools, heart surgery and the disability certificate.','تنظیمیں، اسکول، دل کا آپریشن اور معذوری کا سرٹیفکیٹ۔',0)]
CH=''.join(f'<a class="tc" href="{h}" style="--k:{k}">{strip(o)}<span class="ib">{ic(i)}</span><span class="tx"><strong>{t(e,u)}</strong><span>{t(d,v)}</span></span></a>' for i,h,o,k,e,u,d,v,_ in cards)
th=[('move','Physiotherapy','فزیوتھراپی','helps with head control, sitting, standing and walking.','سر سنبھالنے، بیٹھنے، کھڑے ہونے اور چلنے میں مدد دیتی ہے۔'),
('talk','Speech and language therapy','اسپیچ اینڈ لینگویج تھراپی','helps with feeding first, then communication. Many children learn to talk after some delay. Signs and pictures can help until then.','پہلے کھانے پینے میں، پھر بات چیت میں مدد دیتی ہے۔ بہت سے بچے کچھ دیر سے بولنا سیکھتے ہیں۔ تب تک اشارے اور تصویریں مدد کر سکتی ہیں۔'),
('hand','Occupational therapy','آکوپیشنل تھراپی','helps with using the hands, play, dressing and eating.','ہاتھوں کے استعمال، کھیل، کپڑے پہننے اور کھانے میں مدد دیتی ہے۔')]
TH=''.join(f'<li><span class="disc">{ic(i)}</span><div><h3>{t(a,b)}</h3><p>{t(c[0].upper()+c[1:],d)}</p></div></li>' for i,a,b,c,d in th)
tips=[('Hearing and talking','سننا اور بولنا','Face your child, speak clearly, and add signs or pictures.','بچے کی طرف منہ کر کے صاف بولیں، اور ساتھ اشارے یا تصویریں استعمال کریں۔','#other'),
('Milestones','نشوونما','Compare your child with last month, not with a brother, sister or cousin.','بچے کا موازنہ پچھلے مہینے سے کریں، بہن بھائی یا کزن سے نہیں۔','#milestones'),
('Sleep','نیند','Take a phone video of the sleep that worries you and show the doctor.','نیند میں جو بات پریشان کرے اس کی فون پر ویڈیو بنائیں اور ڈاکٹر کو دکھائیں۔','#other'),
('Daily routine','روزمرہ معمول','Routines, pictures and short clear words.','معمول، تصویریں، اور مختصر صاف الفاظ۔','#other')]
TP=''.join(f'<li><a href="{h}"><h3>{t(a,b)}</h3><p>{t(c,d)}</p></a></li>' for a,b,c,d,h in tips)
ages=[('Birth to 1 month','پیدائش سے 1 ماہ'),('1 month to 1 year','1 ماہ سے 1 سال'),('1 to 5 years','1 سے 5 سال')]
ck=[('Heart scan (echo)','دل کا الٹراساؤنڈ (ایکو)',('Yes, even if a scan in pregnancy was normal','جی ہاں، چاہے حمل کا الٹراساؤنڈ نارمل ہو'),('If there are concerns','اگر کوئی تشویش ہو'),('As the doctor advises','ڈاکٹر کے مشورے کے مطابق')),
('Thyroid (TSH blood test)','تھائیرائیڈ (خون کا ٹیسٹ TSH)',('Yes','جی ہاں'),('At 6 months and 1 year','6 ماہ اور 1 سال پر'),('Every year','ہر سال')),
('Blood count','خون کا ٹیسٹ (CBC)',('Yes','جی ہاں'),('Every year, with iron tests','ہر سال، آئرن کے ٹیسٹ کے ساتھ'),('Every year, with iron tests','ہر سال، آئرن کے ٹیسٹ کے ساتھ')),
('Hearing','سماعت',('Yes','جی ہاں'),('Every 6 months','ہر 6 ماہ بعد'),('Every 6 months until each ear tests normal','ہر 6 ماہ بعد، جب تک دونوں کان نارمل نہ آئیں')),
('Eyes','آنکھیں',('Yes','جی ہاں'),('At 1 year, or sooner if concerned','1 سال پر، یا تشویش ہو تو پہلے'),('Every year','ہر سال')),
('Growth','نشوونما (وزن اور قد)',('Every visit','ہر معائنے پر'),('Every visit, on Down syndrome charts','ہر معائنے پر، ڈاؤن سنڈروم کے چارٹ پر'),('Every visit','ہر معائنے پر')),
('Sleep study','نیند کا معائنہ',None,None,('Once, between 3 and 4 years','ایک بار، 3 سے 4 سال کی عمر میں'))]
AG=''.join(f'<input type="radio" name="age" id="ag{i}" {"checked" if i==0 else ""}><label for="ag{i}">{t(*a)}</label>' for i,a in enumerate(ages))
AP=''.join(f'<dl class="ap ap{i}">'+''.join(f'<div><dt>{t(c[0],c[1])}</dt><dd>{t(*c[2+i])}</dd></div>' for c in ck if c[2+i])+'</dl>' for i in range(3))
vids=[('A message for new parents','نئے والدین کے نام پیغام',(2,N,P,Y)),('Physiotherapy at home','گھر پر فزیوتھراپی',(4,B,R,Y)),('First words, signs and pictures','پہلے الفاظ، اشارے اور تصویریں',(5,P,Y,N))]
VD=''.join(f'<li><button type="button" class="vid" data-yt="" disabled>{strip(o,4)}<svg class="play" viewBox="0 0 80 80" aria-hidden="true"><circle cx="40" cy="40" r="38" fill="#fff"/><path d="M32 24v32l26-16Z" fill="{N}"/></svg></button><h3>{t(a,b)}</h3><p>{t("Video coming later","ویڈیو بعد میں آئے گی")}</p></li>' for a,b,o in vids)
kd=[('Karachi','کراچی','021-34395377','+922134395377'),('Islamabad','اسلام آباد','051-2376377','+92512376377'),('Faisalabad','فیصل آباد','041-8555515','+92418555515'),('Hyderabad','حیدرآباد','022-2780555','+92222780555')]
KD=''.join(f'<li><span>{t(a,b)}</span><a href="tel:{n}" dir="ltr">{p}</a></li>' for a,b,p,n in kd)
