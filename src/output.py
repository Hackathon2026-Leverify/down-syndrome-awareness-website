# Writes the website (site/) and a one-file preview (preview.html).
import shutil,html as H_
SITE_NAME=('Down Syndrome Guide','ڈاؤن سنڈروم گائیڈ')  # change here, then rebuild: updates every page
SITE_URL=''      # set to https://the-domain once it is bought: adds canonical links, language links and a sitemap
BANNER=False     # True shows a "Draft" strip at the top of every page
DRAFT=True       # True hides the site from search engines. Set to False once the domain is connected
PG={ # id: (file, title en, title ur, description en, description ur)
'home':('index','Down syndrome: kind, clear help for parents','ڈاؤن سنڈروم: والدین کے لیے واضح اور ہمدردانہ مدد','Down syndrome help for parents, in English and Urdu: what to do first, health checks, therapy, play at home, and where to find support.','والدین کے لیے ڈاؤن سنڈروم کی رہنمائی: پہلے کیا کریں، صحت کے معائنے، تھراپی، گھر پر کھیل، اور مدد کہاں ملے گی۔'),
'start':('new-parents','New baby with Down syndrome: start here','بچے کو ڈاؤن سنڈروم ہے؟ یہاں سے شروع کریں','Just told your baby has Down syndrome? What to do tonight, what it means, what to ask the doctor, and when to go to hospital.','ابھی پتا چلا کہ بچے کو ڈاؤن سنڈروم ہے؟ آج رات کیا کریں، اس کا مطلب کیا ہے، اور ڈاکٹر سے کیا پوچھیں۔'),
'story':('our-story','Our story: Mom and Dad on having a baby with Down syndrome','ہماری کہانی: امی اور ابو کی زبانی','One family’s true story of the night they were told, from Mom’s side and Dad’s side, and how the fog lifted.','ایک خاندان کی سچی کہانی: جس رات انہیں بتایا گیا، امی اور ابو دونوں کی زبانی۔'),
'families':('stories','Stories from families with Down syndrome','ڈاؤن سنڈروم والے خاندانوں کی کہانیاں','Real stories from families raising children with Down syndrome.','ڈاؤن سنڈروم والے بچوں کے خاندانوں کی سچی کہانیاں۔'),
'myths':('myths','Down syndrome myths and facts: cousin marriage, age, family history','ڈاؤن سنڈروم کی غلط فہمیاں: کزن میرج، عمر، خاندان','Is it caused by cousin marriage? Only older parents? Will it happen again? Common Down syndrome myths, answered with sources.','کیا یہ کزن میرج سے ہوتا ہے؟ کیا صرف زیادہ عمر میں؟ کیا دوبارہ ہوگا؟ عام غلط فہمیوں کے جواب، حوالوں کے ساتھ۔'),
'health':('health','Down syndrome health checks by age','ڈاؤن سنڈروم: عمر کے مطابق صحت کے معائنے','Which health checks a child with Down syndrome needs from birth to five: heart, thyroid, hearing, eyes and more.','پیدائش سے پانچ سال تک ڈاؤن سنڈروم والے بچے کے ضروری معائنے: دل، تھائیرائیڈ، سماعت، آنکھیں اور دیگر۔'),
'ill':('when-your-child-is-ill','When a child with Down syndrome is ill: danger signs','ڈاؤن سنڈروم والا بچہ بیمار ہو تو: خطرے کی علامات','Danger signs that mean go to hospital now, what to do at home, and what not to do.','کن علامات پر فوراً ہسپتال جائیں، گھر پر کیا کریں، اور کیا نہ کریں۔'),
'first':('first-five-years','Down syndrome milestones and checks: birth to five years','ڈاؤن سنڈروم: پیدائش سے پانچ سال تک معائنے اور بڑھتے قدم','When babies with Down syndrome sit, crawl and walk, which checks are due, and how to start therapy early.','ڈاؤن سنڈروم والے بچے کب بیٹھتے، رینگتے اور چلتے ہیں، کون سے معائنے ضروری ہیں، اور تھراپی کیسے شروع کریں۔'),
'heart':('heart-conditions','Down syndrome and heart conditions: signs, tests, treatment','ڈاؤن سنڈروم اور دل کے امراض: علامات، ٹیسٹ، علاج','About half of babies with Down syndrome have a heart condition. Signs to watch for, the echo scan, and treatment.','ڈاؤن سنڈروم والے تقریباً آدھے بچوں کو دل کا مسئلہ ہوتا ہے۔ علامات، ایکو ٹیسٹ اور علاج۔'),
'other':('other-health-conditions','Down syndrome: thyroid, hearing, eyes, sleep, seizures, autism','ڈاؤن سنڈروم: تھائیرائیڈ، سماعت، آنکھیں، نیند، دورے، آٹزم','Conditions that can come with Down syndrome: signs, who to see, tests, treatment and warning signs.','ڈاؤن سنڈروم کے ساتھ ہونے والے مسائل: علامات، کس کو دکھائیں، ٹیسٹ، علاج اور خطرے کی علامات۔'),
'therapies':('therapy','Down syndrome therapy: physiotherapy, speech, occupational','ڈاؤن سنڈروم کی تھراپی: فزیوتھراپی، اسپیچ، آکوپیشنل','What each therapy does for a child with Down syndrome, and why to start early.','ڈاؤن سنڈروم والے بچے کے لیے ہر تھراپی کیا کرتی ہے، اور جلد شروع کیوں کریں۔'),
'athome':('at-home','Down syndrome activities at home: crawling, talking, play','گھر پر سرگرمیاں: رینگنا، بولنا، کھیلنا','Simple things to do at home with a child with Down syndrome, using socks, snacks and the sofa.','ڈاؤن سنڈروم والے بچے کے ساتھ گھر پر کرنے کی آسان سرگرمیاں: جرابیں، کھانا اور صوفہ۔'),
'videos':('videos','Down syndrome videos for parents','والدین کے لیے ڈاؤن سنڈروم کی ویڈیوز','Short videos for parents of children with Down syndrome.','ڈاؤن سنڈروم والے بچوں کے والدین کے لیے مختصر ویڈیوز۔'),
'help':('find-help','Down syndrome help: Lahore, Karachi, Islamabad, Faisalabad, Hyderabad','ڈاؤن سنڈروم کے لیے مدد: لاہور، کراچی، اسلام آباد، فیصل آباد، حیدرآباد','Phone numbers for Down syndrome support, therapy, special education, heart surgery and the disability certificate.','ڈاؤن سنڈروم کے لیے مدد، تھراپی، خصوصی تعلیم، دل کے آپریشن اور معذوری کے سرٹیفکیٹ کی معلومات اور فون نمبر۔'),
'doctors':('for-doctors','For doctors: how to tell parents about Down syndrome','ڈاکٹروں کے لیے: والدین کو ڈاؤن سنڈروم کے بارے میں کیسے بتائیں','How to share a Down syndrome diagnosis with parents, and what to check before discharge.','والدین کو ڈاؤن سنڈروم کی خبر کیسے دیں، اور ہسپتال سے چھٹی سے پہلے کیا دیکھیں۔'),
'schools':('for-schools','For schools: teaching and including a child with Down syndrome','اسکولوں کے لیے: ڈاؤن سنڈروم والے بچے کو پڑھانا اور شامل کرنا','How teachers and principals can support a child with Down syndrome in class, build friendships, and create a culture of inclusion.','اساتذہ اور پرنسپل ڈاؤن سنڈروم والے بچے کی کلاس میں مدد کیسے کریں، دوستی کیسے بڑھائیں، اور سب کو ساتھ لے کر چلنے کا ماحول کیسے بنائیں۔'),
'pages':('all-pages','All pages','تمام صفحات','Every page on this website.','اس ویب سائٹ کے تمام صفحات۔')}
ATTR={'Main':'مرکزی مینو','Footer':'نیچے کا مینو','Age':'عمر','At home topics':'گھر پر کے موضوعات','Whose story':'کس کی کہانی','On this page':'اس صفحے پر','A baby girl in a pink dress with a flower headband, holding a leaf':'گلابی کپڑوں اور پھولوں والے ہیئر بینڈ میں ایک بچی، ہاتھ میں پتا لیے ہوئے','Illustration: two parents leaning over their sleeping baby':'تصویر: امی ابو اپنے سوئے ہوئے بچے پر جھکے ہوئے'}
name=t(*SITE_NAME)
banner=f'<div class="dr">{t("Draft. Still being finished.","مسودہ۔ ابھی مکمل نہیں ہوا۔")}</div>' if BANNER else ''
def head(btn):return f'<a class="skip" href="#main">{t("Skip to content","مواد پر جائیں")}</a>\n{banner}\n<header class="top"><div class="in"><a class="brand" href="#home">{logo}<span>{name}</span></a><nav class="nv" id="nv" aria-label="Main">{NV}<a class="sos" href="#ill">{t("Child ill?","بچہ بیمار ہے؟")}</a></nav>{btn}<button type="button" id="mb" aria-expanded="false" aria-controls="nv">{t("Menu","مینو")}</button></div></header>'
foot=f'<footer class="ft"><div class="in"><div><a class="brand" href="#home">{logo}<span>{name}</span></a><p>{t("General information, not medical advice. Always speak to your child’s doctor.","یہ عام معلومات ہیں، طبی مشورہ نہیں۔ ہمیشہ اپنے بچے کے ڈاکٹر سے بات کریں۔")}</p></div><nav aria-label="Footer"><a href="#story">{t("Our story","ہماری کہانی")}</a>{NV}<a href="#doctors">{t("For doctors","ڈاکٹروں کے لیے")}</a><a href="#schools">{t("For schools","اسکولوں کے لیے")}</a><a href="#pages">{t("All pages","تمام صفحات")}</a></nav></div></footer>'
css=open(D+'site.css').read();js=open(D+'site.js').read()
FONT=[('Figtree','400 700','fig.woff2'),('Noto Nastaliq Urdu','400 700','nast.woff2')]
ff=lambda src:''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:swap;src:url({src(f)}) format('woff2')}}\n" for n,w,f in FONT)
robots='<meta name="robots" content="noindex,nofollow">' if DRAFT else ''
META='<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
# --- one-file preview
b64=lambda f:base64.b64encode(open(D+'fonts/'+f,'rb').read()).decode()
lb='<button type="button" id="lang"><span class="en" lang="ur">اردو</span><span class="ur" lang="en">English</span></button>'
open(W+'preview.html','w').write(f'<!DOCTYPE html>\n<html lang="en" dir="ltr"><head>{META}{robots}<title>Preview</title><style>{ff(lambda f:"data:font/woff2;base64,"+b64(f))}</style><style>{css}</style></head><body>{head(lb)}<main id="main">{home}{views}</main>{dlg}{foot}<script>{js}</script><script>{open(D+"preview.js").read()}</script></body></html>')
# --- separate pages
O=W+'site/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'assets')
for _,_,f in FONT:shutil.copy(D+'fonts/'+f,O+'assets/'+f)
shutil.copy(D+'photos/front-page-cutout.webp',O+'assets/photo.webp')
shutil.copy(D+'fonts/nast-button.woff2',O+'assets/nast-button.woff2')
# English pages need Urdu letters only on the language button, so they load a tiny font instead of the full one
open(O+'assets/site.css','w').write(ff(lambda f:f)+"@font-face{font-family:'Urdu Button';font-weight:400;font-display:swap;src:url(nast-button.woff2) format('woff2')}\n"+css+'.top a#lang[lang=ur]{font-family:"Urdu Button",serif}\n');open(O+'assets/site.js','w').write(js)
V=BeautifulSoup(home+views,'html.parser');SEC={'home':V.find(id='home')};SEC.update({v['id']:v for v in V.select('.view')});assert set(SEC)==set(PG),set(SEC)^set(PG)
WHERE={}
for p,e in SEC.items():
    for x in e.find_all(id=True):WHERE[x['id']]=p
def shell(l,title,extra,body):
    font='nast.woff2' if l=='ur' else 'fig.woff2'
    return f'<!DOCTYPE html>\n<html lang="{l}" dir="{"rtl" if l=="ur" else "ltr"}"><head>{META}{robots}<title>{title}</title>{extra}<meta name="theme-color" content="#cfe2f3"><link rel="icon" href="/assets/icon.svg" type="image/svg+xml"><link rel="preload" href="/assets/{font}" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/site.css"></head><body>\n{body}\n<script src="/assets/site.js" defer></script></body></html>\n'
def page(p,l):
    ur=l=='ur';f,te,tu,de,du=PG[p];title,desc=(tu,du) if ur else (te,de);nm=SITE_NAME[ur];path=lambda i,u:('/ur' if u else '')+('/' if PG[i][0]=='index' else f'/{PG[i][0]}/')
    sw=f'<a id="lang" href="{path(p,not ur)}" lang="{"en" if ur else "ur"}" hreflang="{"en" if ur else "ur"}">{"English" if ur else "اردو"}</a>'
    d=BeautifulSoup(f'{head(sw)}<main id="main">{SEC[p]}</main>{dlg if p=="home" else ""}{foot}','html.parser')
    for x in d.select('.en' if ur else '.ur'):x.decompose()
    m=d.find(id=p)
    if p!='home':del m['hidden']
    for x in d.find_all(True):
        if ur:
            for a in('aria-label','alt'):
                if x.get(a) in ATTR:x[a]=ATTR[x[a]]
            if x.name=='title' and x.string in ATTR:x.string=ATTR[x.string]
            if (x.get('id') or '').endswith('-ur'):x['id']=x['id'][:-3]
            if x.get('data-u'):x['data-l']=x['data-u']
            if x.get('aria-label','').startswith('Source '):x['aria-label']=x['aria-label'].replace('Source ','حوالہ ',1)
        if x.has_attr('data-u'):del x['data-u']
        if x.name=='img' and x['src'].startswith('data:'):x['src']='/assets/photo.webp'
        h=x.get('href','')
        if x.name=='a' and h.startswith('#') and h!='#main':
            i=h[1:]
            if i in PG:x['href']=path(i,ur)
            else:
                w=WHERE[i];i=i[:-3] if i.endswith('-ur') else i;x['href']=('' if w==p else path(w,ur))+'#'+i
            if x['href']==path(p,ur) and x.find_parent('nav',id='nv'):x['aria-current']='page'
    links=''
    if SITE_URL:
        links=f'<link rel="canonical" href="{SITE_URL}{path(p,ur)}"><link rel="alternate" hreflang="en" href="{SITE_URL}{path(p,0)}"><link rel="alternate" hreflang="ur" href="{SITE_URL}{path(p,1)}"><meta property="og:url" content="{SITE_URL}{path(p,ur)}">'
    e=H_.escape
    out=O+path(p,ur).lstrip('/');os.makedirs(out,exist_ok=True)
    open(out+'index.html','w').write(shell(l,e(title)+' | '+e(nm),f'<meta name="description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:locale" content="{"ur_PK" if ur else "en_GB"}">{links}',d))
for p in PG:
    for l in('en','ur'):page(p,l)
open(O+'assets/icon.svg','w').write(logo.replace('<svg class="lg"','<svg xmlns="http://www.w3.org/2000/svg"').replace(' aria-hidden="true"',''))
# "not found" pages, built from the All pages frame
for l,pre,tt,h,b,go in (('en','','Page not found','This page has moved, or never existed.','You are not lost. Start again from the front page.','Go to the front page'),('ur','ur/','صفحہ نہیں ملا','یہ صفحہ یہاں نہیں ہے۔','فکر نہ کریں۔ پہلے صفحے سے دوبارہ شروع کریں۔','پہلے صفحے پر جائیں')):
    d=BeautifulSoup(open(O+pre+'all-pages/index.html').read(),'html.parser');m=d.find(id='main');m.clear();L=f' lang="{l}"'
    m.append(BeautifulSoup(f'<section class="view"><div class="vh" style="background:{BUT}"><div class="in"><h1><span{L}>{h}</span></h1><p><span{L}>{b}</span></p><div class="cta"><a class="btn" href="/{pre}"><span{L}>{go}</span></a></div></div></div></section>','html.parser'))
    d.title.string=tt
    if not d.find('meta',attrs={'name':'robots'}):d.head.append(d.new_tag('meta',attrs={'name':'robots','content':'noindex'}))
    for x in d.select('link[rel=canonical],link[rel=alternate],meta[property],meta[name=description]'):x.decompose()
    d.find(id='lang')['href']='/' if l=='ur' else '/ur/'
    open(O+pre+'404.html','w').write(str(d))
open(O+'_redirects','w').write('/ur/*  /ur/404.html  404\n')
if DRAFT:open(O+'_headers','w').write('/*\n  X-Robots-Tag: noindex, nofollow\n')
if SITE_URL and not DRAFT:
    pt=lambda v,q:SITE_URL+q+('' if v[0]=='index' else v[0]+'/')
    open(O+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{pt(v,q)}</loc></url>' for v in PG.values() for q in('/','/ur/'))+'</urlset>\n')
    open(O+'robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n')
print('pages written:',len(PG)*2)
vis=re.sub(r'<[^>]+>',' ',re.sub(r'<(details class="src").*?</details>','',home+views+foot+dlg,flags=re.S));print('country name in our text:',[vis[max(0,m.start()-40):m.end()+20] for m in re.finditer('Pakistan|پاکستان',vis)])
