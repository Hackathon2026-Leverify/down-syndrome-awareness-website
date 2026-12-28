# The longer pages. English lives in guide.html. Urdu lives in urdu.txt, one numbered line for each English line in keys.json.
# In urdu.txt: [] copies the next reference, <a>..</a> the next link, {a} a whole link (phone numbers), **bold**.
import json
from bs4 import BeautifulSoup
KEYS=json.load(open(D+'keys.json'));UR=dict(l.rstrip('\n').split('|',1) for l in open(D+'urdu.txt'))
LEAF=['h1','h2','h3','p','li','dt','dd','summary','th','td']
def norm(h):return re.sub(r'\s+',' ',re.sub(r'<sup class="ref">(.*?)</sup>',lambda m:'['+','.join(re.findall(r'>(\d+)</a>',m[1]))+']',h)).strip()
def urdu(h):
    u=UR[str(KEYS.index(norm(h))+1)];refs=re.findall(r'<sup class="ref">.*?</sup>',h);links=re.findall(r'<a [^>]*>.*?</a>',re.sub(r'<sup class="ref">.*?</sup>','',h))
    assert u.count('[]')==len(refs) and u.count('<a>')+u.count('{a}')==len(links),u
    for x in refs:u=u.replace('[]',x,1)
    for x in links:
        i,j=u.find('<a>'),u.find('{a}')
        u=u.replace('{a}',x.replace('<a ','<a dir="ltr" ',1),1) if i<0 or 0<=j<i else u.replace('<a>',re.match('<a [^>]*>',x)[0],1)
    u=re.sub(r'\d+°C',r'<bdi dir="ltr">\g<0></bdi>',u)
    return re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',u)
GD=BeautifulSoup(open(D+'guide.html').read(),'html.parser')
def sources(ol):return '<details class="src"><summary>'+t('Sources','حوالہ جات')+'</summary><ol>'+ol.decode_contents().replace('<a ','<a target="_blank" rel="noopener" lang="en" ')+'</ol></details>'
def tidy(b):
    for ol in b.select('ol.src'):
        h=ol.find_previous('h2');h.decompose();ol.replace_with(BeautifulSoup(sources(ol),'html.parser'))
    for w in b.select('.w'):w.unwrap()
def guide(k,col,wide=False):
    global views
    s=GD.find(id='p-'+k)
    if k=='start':
        H={}
        for l in('en','ur'):
            b=s.find('div',class_=l);hd=b.find('header').extract();H[l]=(hd.h1.decode_contents(),hd.p.decode_contents());tidy(b)
        body=f'<div class="gd">{s.decode_contents()}</div>';(e,ce),(u,cu)=H['en'],H['ur']
    else:
        for n in s.find_all(LEAF):
            if n.find(LEAF) or n.find_parent('ol',class_='src'):continue
            h=n.decode_contents()
            if not h.strip():continue
            if n.get('data-l'):n['data-u']=UR[str(KEYS.index(n['data-l'])+1)]
            u=urdu(h);n.clear();n.append(BeautifulSoup(t(h,u),'html.parser'))
        hd=s.find('header').extract();g=lambda x:(x.find('span',class_='en').decode_contents(),x.find('span',class_='ur').decode_contents())
        (e,u),(ce,cu)=g(hd.h1),g(hd.p);b=s.find('div',attrs={'lang':'en'});tidy(b);nav=''
        for i,h in enumerate(b.find_all('h2')):
            h['id']=h.get('id') or f'{k}-{i+1}';nav+=f'<li><a href="#{h["id"]}">{h.decode_contents()}</a></li>'
        for dtl in b.find_all('details',class_=False):dtl['class']='mv'
        inner=b.decode_contents()
        body=f'<div class="gd gd2"><nav class="toc" aria-label="On this page"><strong>{t("On this page","اس صفحے پر")}</strong><ul>{nav}</ul></nav><div>{inner}</div></div>' if nav.count('<li>')>2 else f'<div class="gd">{inner}</div>'
    views+=view(k,col,e,u,ce,cu,body)
for k,c in (('start',BUT),('ill',BLU),('first',MIN),('heart',BLU),('other',LIL),('help',SKY),('doctors',SKY),('schools',BUT)):guide(k,c)
ALL=[('For parents','والدین کے لیے',[('story','Our story','ہماری کہانی'),('start','New parents: start here','نئے والدین: یہاں سے شروع کریں'),('myths','Myth breakers','غلط فہمیاں'),('families','Stories','کہانیاں'),('help','Find help','مدد تلاش کریں')]),
('Health','صحت',[('ill','When your child is ill','جب بچہ بیمار ہو'),('health','Health checks by age','عمر کے مطابق معائنے'),('first','The first year, and up to five','پہلا سال، اور پانچ سال تک'),('heart','Heart conditions','دل کے امراض'),('other','Other health conditions','صحت کے دوسرے مسائل')]),
('Learning and play','سیکھنا اور کھیلنا',[('therapies','Therapy','تھراپی'),('athome','At home','گھر پر'),('videos','Videos','ویڈیوز')]),
('For professionals','ماہرین کے لیے',[('doctors','For doctors: how to tell parents, gently','ڈاکٹروں کے لیے: والدین کو نرمی سے کیسے بتائیں'),('schools','For schools: every child belongs','اسکولوں کے لیے: کلاس ہر بچے کی ہے')])]
views+=view('pages',MIN,'All pages','تمام صفحات','Everything, in one place.','سب کچھ، ایک جگہ۔','<div class="allp">'+''.join(f'<div><h2>{t(e,u)}</h2><div class="links">'+''.join(f'<a href="#{i}">{t(a,b)}{arrow}</a>' for i,a,b in L)+'</div></div>' for e,u,L in ALL)+'</div>')
