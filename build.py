from pathlib import Path
from html import escape as esc
from urllib.parse import quote
from xml.sax.saxutils import escape as xml_esc
import json,os,re,shutil
data=json.loads(Path('content.json').read_text())
out=Path('public')
base_path=os.environ.get('SITE_BASE_PATH','').rstrip('/')
site_url=os.environ.get('SITE_URL','https://tanishq2033.github.io/swetal-logistics-website').rstrip('/')
media_base_url=os.environ.get('SITE_MEDIA_BASE_URL','').rstrip('/')
(out/'assets').mkdir(parents=True,exist_ok=True)
for f in Path('assets').iterdir():
 if f.suffix in ('.webp','.png') or (f.suffix=='.mp4' and not media_base_url):shutil.copy2(f,out/'assets')
if (Path('assets')/'partners').is_dir():
 (out/'assets'/'partners').mkdir(parents=True,exist_ok=True)
 for f in (Path('assets')/'partners').iterdir():
  if f.suffix in ('.webp','.png'):shutil.copy2(f,out/'assets'/'partners')
if (Path('assets')/'testimonials').is_dir():
 (out/'assets'/'testimonials').mkdir(parents=True,exist_ok=True)
 for f in (Path('assets')/'testimonials').iterdir():
  if f.suffix in ('.webp','.png'):shutil.copy2(f,out/'assets'/'testimonials')
for f in ['site.css','site.js']:shutil.copy2(f,out)
names=['Home','About Swetal','Our founder','Awards & certifications','Client experience','Why Nagpur','Our team','Warehousing','Road transportation','Material handling','Private railway siding','Cold storage','Supply chain management','Infrastructure','Sustainability','Insights','Careers','Contact us','Third-party logistics','Steel stockyard','Carrying & forwarding']
images='road road-4 founder-1__sharpen award material road-5 team-3 warehouse-bg road material railwaysiding cold management infrastructure solar-panel-1 DISPATCH supply2 gate truck-ai steel DISPATCH'.split()
service_blurbs={
 7:('STORAGE','Open yards & racked covered sheds on Bhandara Road.'),
 8:('FREIGHT','300+ owned and 410 attached GPS-tracked vehicles.'),
 9:('HANDLING','EOT cranes from 5 to 45 tonnes, forklifts and reach trucks.'),
 10:('RAIL','Direct Indian Railways connection for rake loading & unloading.'),
 11:('COLD CHAIN','Temperature and humidity controlled storage for grains & spices.'),
 12:('END-TO-END','Inbound transport, warehousing, procurement & reporting.'),
 18:('CONTRACT','3PL consolidation and regional dispatch across central India.'),
 19:('STEEL','Dedicated stockyard serving Tata Steel, SAIL and JSW.'),
 20:('C&F / CFA','Stock holding and distributor dispatch across Vidarbha.'),
 1:('GROUP','Three decades of Mukund Group industrial logistics.'),
 13:('FACILITY','1.5M sq ft park with six 60–100 MT weighbridges.'),
 5:('LOCATION','NH-44, NH-53 & NH-47 — 24–30 hrs from India’s metros.')
}
arrow_svg='<svg class="ico" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M4 12L12 4M5.5 4H12V10.5"/></svg>'
down_svg='<svg class="ico" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M8 3V12.5M4 8.5L8 12.5L12 8.5"/></svg>'
diag_svg='<svg class="ico" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M4 4L12 12M12 5.5V12H5.5"/></svg>'
chev_svg='<svg class="chev" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M2.5 4.5L6 8L9.5 4.5"/></svg>'
paths=['/'+(r[0] or 'home') for r in data['meta']]
services=[7,8,9,10,11,12,18,19,20]
company=[1,2,3,4,5,6,14]
def link(i):return f'<a href="{paths[i]}">{names[i]}</a>'
def group(title,ids):return f'<details><summary>{title}{chev_svg}</summary><div>'+''.join(map(link,ids))+'</div></details>'
logo='<a class="logo" href="/home"><img src="/assets/logo.png" alt="Swetal Logistics"></a>'
header=f'''<header>{logo}<nav>{link(0)}{group('Company',company)}{group('Services',services)}{link(13)}{link(15)}{link(16)}</nav><a class="btn" href="/contacts">Contact us {arrow_svg}</a><button id="menu" aria-label="Toggle menu" aria-expanded="false"><svg viewBox="0 0 24 24" width="22" height="22" stroke="currentColor" stroke-width="1.8" fill="none"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button></header>'''
address='16 Km Stone, NH-53, Bhandara Road, Mahalgaon, Nagpur 441202, Maharashtra'
contact=f'''<a href="https://www.google.com/maps/search/?api=1&amp;query=Swetal+Logistic+Mahalgaon+Nagpur">{address}</a><a href="tel:+919822202660">+91 98222 02660</a><a href="tel:+919822239884">+91 98222 39884</a><a href="mailto:swetal.logistics@gmail.com">swetal.logistics@gmail.com</a>'''
footer=f'''<footer><div>{logo}<p>A Mukund Group company</p><a class="ext" href="https://www.linkedin.com/showcase/swetal-logistics/">LinkedIn {arrow_svg}</a><a class="ext" href="https://mukundainfraventures.in/">Real estate {arrow_svg}</a></div><div><b>Company</b>{''.join(map(link,company+[15,16]))}</div><div><b>Services</b>{''.join(map(link,services+[13]))}</div><div><b>Contact</b>{contact}<a class="ext" href="/contacts">Send an enquiry {arrow_svg}</a></div></footer>
<button id="chat" aria-label="Enquire on WhatsApp">Chat with us {arrow_svg}</button>
<dialog id="guide"><button class="close" aria-label="Close">×</button><h2>How can we help?</h2><form id="quick"><label>Service<select name="service">{''.join('<option>'+names[i]+'</option>' for i in services)}</select></label><label>Your requirement<textarea required name="note" placeholder="Cargo, volume and destination"></textarea></label><button class="btn">Continue to WhatsApp {arrow_svg}</button></form></dialog>
<dialog id="player"><button class="close" aria-label="Close film">×</button><div></div></dialog>'''
def cards(ids,indexed=False,random_topics=False):
 items=[]
 for idx,i in enumerate(ids,1):
  tag,blurb=service_blurbs.get(i,('',''))
  meta=f'<div class="card-meta"><span>{idx:02d}</span><em>{tag}</em></div>' if indexed else ''
  desc=f'<p>{esc(blurb)}</p>' if blurb else ''
  hidden=' hidden' if random_topics and idx>3 else ''
  items.append(f'<a class="card"{hidden} href="{paths[i]}"><div class="card-img"><img loading="lazy" src="/assets/{images[i]}.webp" alt="{esc(names[i])}"></div><div class="card-body">{meta}<h3>{esc(names[i])} {arrow_svg}</h3>{desc}</div></a>')
 cls='ledger' if indexed else 'grid'
 attr=' data-random-topics' if random_topics else ''
 return f'<div class="{cls}"{attr}>'+''.join(items)+'</div>'
def explore_cards(current):
 return cards([service for service in services if service!=current],random_topics=True)
def canonical_url(path):
 route='/' if path.strip('/') in ('','home') else '/'+path.strip('/')+'/'
 return site_url+route
def write(path,title,desc,body,preload=''):
 font_url='https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;600;700&display=swap'
 fonts=f'<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preload" href="{font_url}" as="style" onload="this.onload=null;this.rel=\'stylesheet\'"><noscript><link href="{font_url}" rel="stylesheet"></noscript>'
 intro='<div class="brand-intro" aria-hidden="true"><div class="bi-inner"><img src="/assets/mukund-group-logo.png" alt="" decoding="sync" fetchpriority="high"><span class="bi-line"></span></div></div>' if path=='/home' else ''
 canonical=canonical_url(path)
 image_url=site_url+'/assets/warehouse-hall.webp'
 organization={
  '@context':'https://schema.org',
  '@type':'Organization',
  'name':'Swetal Logistics',
  'url':site_url+'/',
  'logo':site_url+'/assets/logo.png',
  'email':'swetal.logistics@gmail.com',
  'telephone':['+91 98222 02660','+91 98222 39884'],
  'address':{
   '@type':'PostalAddress',
   'streetAddress':'16 Km Stone, NH-53, Bhandara Road, Mahalgaon',
   'addressLocality':'Nagpur',
   'postalCode':'441202',
   'addressRegion':'Maharashtra',
   'addressCountry':'IN'
  },
  'sameAs':['https://www.linkedin.com/showcase/swetal-logistics/']
 }
 structured_data=f'<script type="application/ld+json">{json.dumps(organization,ensure_ascii=False)}</script>' if path=='/home' else ''
 html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{esc(canonical)}"><meta property="og:type" content="website"><meta property="og:site_name" content="Swetal Logistics"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(canonical)}"><meta property="og:image" content="{esc(image_url)}"><meta property="og:image:alt" content="Swetal Logistics warehouse in Nagpur"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{esc(image_url)}"><link rel="icon" href="/assets/logo.png">{structured_data}{preload}{fonts}<link rel="stylesheet" href="/site.css"><script defer src="/site.js"></script></head><body data-base-path="{esc(base_path)}" data-media-base="{esc(media_base_url)}">{intro}{header}<main>{body}</main>{footer}</body></html>'''
 if base_path:
  html=re.sub(r'((?:href|src)=")/',lambda match:match.group(1)+base_path+'/',html)
 file=out/path.strip('/')/'index.html'
 file.parent.mkdir(parents=True,exist_ok=True)
 file.write_text(html)
 if path=='/home':(out/'index.html').write_text(html)
def hero(title,img,label):
 return f'<section class="hero inner"><img class="bg active" src="/assets/{img}.webp" alt=""><div><a href="/home">Home</a> &nbsp; / &nbsp; {label}<h1>{esc(title)}</h1></div></section>'
def rows(items):
 return ''.join(f'<article><h3>{esc(k)}</h3><p>{esc(v)}</p></article>' for k,v in items)
details={
1:[('Mukund Group','Swetal brings the group’s storage, rail handling and road transport operations together at Mahalgaon. Cargo can move from a railway rake into a warehouse and leave by truck from the same site.')],
2:[('Late Shri Mukund Bhai Ved','The founder of Mukund Group built a family enterprise in Nagpur. The next generation continues his work across transport, warehousing and industrial infrastructure.')],
3:[('CII SCALE Award','Supply chain and logistics recognition in 2024.'),('Tata Steel','Best Vendor Service Award for work with the steel industry.')],
4:[('SAIL & Tata Steel','35 lakh tonnes transported.'),('CONCOR','1,00,000 TEUs handled.'),('Steel logistics','5,000 steel rakes handled.')],
5:[('Road connections','NH-44 links north and south India. NH-53 connects the park to the east and west via Bhandara Road.'),('Rail access','Private siding lets consignments transfer between rail, storage and road at the park.')],
6:[(n,r+' · '+b) for n,r,b in data['team']],
7:[('Open yards','Outdoor storage for construction material, containers and machinery with heavy-duty loading zones.'),('Covered sheds','Racked storage for spare parts and palletised inventory, with controlled access and round-the-clock surveillance.')],
8:[('Shreyas Associates','The Mukund Group transport business coordinates road freight and rake handling for steel, cement and fertiliser clients.'),('Request a freight quote','Share the pickup point, destination, load weight and dispatch date with our transport team.')],
9:[('Overhead lifting','EOT cranes handle loads from 5 to 45 tonnes, including steel and heavy industrial goods.'),('Warehouse movement','Forklifts rated for 3 to 5 tonnes and reach trucks move pallets into storage and dispatch areas.')],
10:[('Rail to warehouse','Unload steel and bulk cargo directly at the private siding. Transfer consignments to covered sheds or open yards.'),('Rail to road','Coordinate rake unloading and onward truck dispatch through the same team.')],
11:[('Storage conditions','The team manages temperature and humidity to limit moisture changes in grain, spice and dry fruit inventories.'),('Planning a consignment','Share the commodity, packaging, storage duration and required temperature range to check suitability.')],
12:[('Inbound logistics','Coordinate procurement and deliveries to the warehouse with in-plant material movement.'),('Outbound distribution','Plan dispatch against inventory and customer orders, with reporting across the supply chain.')],
13:[('Weighing','Six electronic weighbridges with capacities from 60 to 100 MT.'),('Lifting and storage','Truck-mounted cranes up to 70 tonnes, overhead cranes up to 45 tonnes and a 400-bin stacker crane.')],
14:[('Solar generation','Solar panels at the facility supply renewable power for warehouse operations.'),('Plantation','Tree planting around the logistics park complements work to improve energy use.')],
18:[('Contract logistics','Consolidate stock from multiple suppliers, store by product and coordinate regional deliveries from Nagpur.')],
19:[('From rake to dispatch','Steel moves from the private siding to the yard by crane. The transport team coordinates onward dispatch by road.')],
20:[('Regional distribution','Hold inventory in Nagpur, coordinate orders and dispatch stock to distributors across Vidarbha and central India.')]}
details[1].append(('Group companies','Anandam Warehouse and Logistics Infrastructures Pvt. Ltd., Shreyas Associates and Swetal Enterprises work together under the Swetal Logistics brand.'))
details[2].extend([('From steel trading to distribution','Mukund Bhai Ved began with iron and steel trading. The group expanded into structural and reinforcement steel, became a consignment agent for Tata Steel and developed a stockyard serving western and southern India.'),('Community work','His support for schools, eye hospitals and homes for older people grew from his own experiences of hardship as a child.')])
details[3].append(('Management systems','ISO 9001 for quality management, ISO 14001 for environmental management and ISO 45001 for occupational health and safety.'))
details[8].append(('Fleet capacity','Over 300 owned and 410 attached vehicles, including trailers rated for 27–42 tonnes and Taurus trucks for 20–30 tonnes. GPS tracking supports journeys between plants and distribution sites.'))
details[18].append(('Industries served','Steel, construction, agriculture, retail, chemicals, paints, tools and pharmaceuticals. The team has handled automotive spare parts since 2006.'))
details[19].append(('Tata Steel recognition','Tata Steel recognised the Nagpur yard in 2016 and gave it the Best Vendor Service Award for 2017–18.'))
films={7:['Swetal'],8:['suraksh'],9:['Swetal','bytrain'],10:['Kanhan-railway','bytrain-update','railway-update']}
partners=[
 ('tata','Tata'),
 ('tata-hitachi','Tata Hitachi'),
 ('tata-agrico','Tata Agrico'),
 ('jindal','Jindal Steel & Power'),
 ('jsw','JSW'),
 ('ashok-leyland','Ashok Leyland'),
 ('uttam','Uttam'),
 ('welspun','Welspun'),
 ('asian-paints','Asian Paints'),
 ('deepak-fertilizers','Deepak Fertilizers & Petrochemicals'),
 ('medplus','MedPlus'),
 ('suruchi','Suruchi'),
 ('karias','Karia’s'),
 ('shah-nanji-nagsi','Shah Nanji Nagsi'),
]
partners_html='<section class="partners" aria-label="Our partners and clients"><div class="sec-head"><div><small>Trusted by industry leaders</small><h2>Our partners</h2></div><p>Long-standing warehousing, rail siding and road transport relationships across steel, infrastructure, paints, pharma and agri-business.</p></div><div class="partner-grid">'+''.join(f'<div class="partner-cell"><img loading="lazy" src="/assets/partners/{slug}.webp" alt="{esc(name)}"></div>' for slug,name in partners)+'</div></section>'
def render_reviews(items,inline=False,more_link=False):
 if inline:
  rows_html=''.join(
   f'<article class="review-row"><img loading="lazy" src="/assets/testimonials/{esc(t["image"])}" alt="{esc(t["name"])}" width="52" height="52"><div><blockquote>“{esc(t["quote"])}”</blockquote><footer><strong>{esc(t["name"])}</strong><span>{esc(t["meta"])}</span><time>{esc(t["date"])}</time></footer></div></article>'
   for t in items
  )
  return f'<section class="reviews reviews-inline" id="reviews" aria-label="Client reviews"><div class="sec-head"><div><small>Client feedback</small><h2>What our clients say</h2></div><p>Notes from Tata Steel, Jindal Steel &amp; Power, Indian Railways and logistics leaders who visited our Nagpur park.</p></div><div class="review-list">{rows_html}</div></section>'
 total=len(items)
 roster=''.join(
  f'<button type="button" class="rev-tab{" active" if idx==0 else ""}" data-rev-idx="{idx}"><img loading="lazy" src="/assets/testimonials/{esc(t["image"])}" alt="" width="38" height="38"><span><strong>{esc(t["name"])}</strong><em>{esc(t["meta"].split(" · ")[-1])}</em></span></button>'
  for idx,t in enumerate(items)
 )
 slides=''.join(
  f'<figure class="rev-slide{" active" if idx==0 else ""}"><div class="rev-top"><span class="rev-org">{esc(t["meta"].split(" · ")[-1])}</span><time>{esc(t["date"])}</time></div><blockquote>“{esc(t["quote"])}”</blockquote><figcaption><img loading="{"eager" if idx==0 else "lazy"}" src="/assets/testimonials/{esc(t["image"])}" alt="{esc(t["name"])}" width="56" height="56"><div><strong>{esc(t["name"])}</strong><span>{esc(t["meta"])}</span></div></figcaption></figure>'
  for idx,t in enumerate(items)
 )
 more=f'<a class="rev-all" href="/experience#reviews">View all {total} {arrow_svg}</a>' if more_link else ''
 return f'<section class="reviews rev-showcase" id="reviews" aria-label="Client reviews"><div class="sec-head"><div><small>Client feedback</small><h2>What our clients say</h2></div>{more}</div><div class="rev-layout"><div class="rev-roster" aria-label="Select a client review">{roster}</div><div class="rev-panel"><div class="rev-stage">{slides}</div><div class="rev-controls"><div class="rev-btns"><button type="button" data-rev-prev aria-label="Previous review">←</button><button type="button" data-rev-next aria-label="Next review">→</button></div><div class="rev-progress" aria-hidden="true"><i data-rev-bar></i></div><span data-rev-count>01 / {total:02d}</span><button type="button" class="rev-pause" data-rev-toggle aria-label="Pause auto scroll">Ⅱ</button></div></div></div></section>'
reviews_home=render_reviews(data['testimonials'],more_link=True)
reviews_all=render_reviews(data['testimonials'],inline=True)
for i,(slug,title,desc) in enumerate(data['meta']):
 body=hero(names[i],images[i],'Services' if i in services else 'Swetal Logistics')
 section=f'<p class="lead">{esc(desc)}</p>'
 if i==0:
  aisle=''.join(f'<a class="sr-aisle {side}" data-z="{z}" href="{href}"><img data-src="/assets/{img}.webp" alt="{alt}"><span>{label} {arrow_svg}</span></a>' for side,z,href,img,alt,label in [
   ('left',0.24,'/transportation','road','Road transportation fleet','Road transportation'),
   ('right',0.24,'/private-railway','railwaysiding','Private railway siding in Nagpur','Private railway siding')])
  gallery=''.join(f'<a class="sr-frame {cls}" href="{href}"><img data-src="/assets/{img}.webp" alt="{alt}"><span>{label} {arrow_svg}</span></a>' for cls,href,img,alt,label in [
   ('founder-frame','/founder','founder-1__sharpen','Late Shri Mukund Bhai Ved, founder of Mukund Group and Swetal Logistics','Our founder'),
   ('','/warehouse','warehouse-bg','Open and covered warehousing in Nagpur','Warehousing'),
   ('center','/steel-stockyard-nagpur','steel','Steel stockyard and overhead EOT cranes','Steel stockyard'),
   ('','/infrastructures','infrastructure','Swetal Logistics park aerial infrastructure','Infrastructure'),
   ('','/awards','award','CII SCALE and Tata Steel vendor awards','Awards')])
  body=f'''<section class="showroom" id="showroom" aria-label="Swetal Logistics virtual warehouse showroom">
  <div class="sr-stage">
   <div class="sr-hall"><img src="/assets/warehouse-hall.webp" alt="Inside a sunlit industrial logistics warehouse" width="1344" height="756" fetchpriority="high" decoding="sync"></div>
   <div class="sr-beam" aria-hidden="true"></div>
   <canvas id="sr-dust" aria-hidden="true"></canvas>
   <div class="sr-vignette" aria-hidden="true"></div>
   <div class="sr-corridor">{aisle}</div>
   <div class="sr-wall" id="sr-gallery" aria-label="Featured showcase wall">{gallery}</div>
   <div class="sr-hero">
    <small>Nagpur · India</small>
    <h1>Moving India<br>from its <em>centre.</em></h1>
    <p>Step inside our warehouse. Warehousing, road transport and private rail access at one logistics park in Nagpur.</p>
    <div class="actions"><button type="button" class="btn" id="sr-enter">Enter showroom {diag_svg}</button><button type="button" data-film="Swetal"><b>▶</b> Watch film</button></div>
   </div>
   <div class="sr-rail">
    <span id="sr-label">01 / Entrance</span>
    <div class="sr-track" aria-hidden="true"><i id="sr-bar"></i></div>
    <a href="#services">Explore services {down_svg}</a>
    <button type="button" id="sr-jump">Fly to gallery {diag_svg}</button>
   </div>
  </div>
 </section>
  <div class="facts"><div><strong>1.5 million</strong><small>sq ft of warehousing</small></div><div><strong>30+ years</strong><small>in logistics</small></div><div><strong>5,000</strong><small>steel rakes handled</small></div></div>
  <section class="founder"><div class="founder-pic"><img src="/assets/founder-1__sharpen.webp" alt="Late Shri Mukund Bhai Ved, founder of Mukund Group and Swetal Logistics" width="852" height="904" loading="lazy"></div><div><small>Our founder</small><h2>Late Shri Mukund Bhai Ved</h2><p>The founder of Mukund Group built a family enterprise in Nagpur. The next generation continues his work across transport, warehousing and industrial infrastructure.</p><a class="btn" href="/founder">Read his story {arrow_svg}</a></div></section>'''
  section='<div class="sec-head"><div><small>Our capabilities</small><h2>Logistics services</h2></div><p>Storage, private rail siding and fleet dispatch run from one integrated park on Bhandara Road, Nagpur.</p></div>'+cards(services,indexed=True)+'<div class="sec-head sub"><div><small>Inside Swetal</small><h2>Group &amp; location</h2></div></div>'+cards([1,13,5])
 elif i==2:
  body=hero(names[i],'warehouse-hall','Swetal Logistics')
  section=f'<div class="founder founder-inline"><div class="founder-pic"><img src="/assets/founder-1__sharpen.webp" alt="Late Shri Mukund Bhai Ved, founder of Mukund Group and Swetal Logistics" width="852" height="904"></div><div><small>Founder</small><h2>Late Shri Mukund Bhai Ved</h2><p>{esc(desc)}</p></div></div>'+rows(details[i])+'<div class="sec-head sub"><div><h2>Explore more</h2></div></div>'+explore_cards(i)
 elif i==15:
  section+='<div class="grid">'
  for j,(num,t,d,c,img,date) in enumerate(data['posts']):
   image=['road-4','road-5','cold','solar-panel-1','road','railwaysiding'][j]
   path='/blog/'+num
   section+=f'<a class="card" href="{path}"><div class="card-img"><img loading="lazy" src="/assets/{image}.webp" alt="{esc(t)}"></div><div class="card-body"><div class="card-meta"><span>{date}</span><em>INSIGHT</em></div><h3>{esc(t)} {arrow_svg}</h3></div></a>'
   write(path,t,d,hero(t,image,'Insights')+f'<section><small>{date}</small><p class="lead">{esc(c)}</p><a class="btn" href="/blogs">← All insights</a></section>')
  section+='</div>'
 elif i==16:
  for t,l,r,d in data['jobs']:
   section+=f'<article><h3>{esc(t)}</h3><p>{l} · {r}</p><p>{esc(d)}</p><a class="ext-link" href="mailto:swetal.logistics@gmail.com?subject={quote("Application for "+t)}">Apply by email {arrow_svg}</a></article>'
  section+='<p class="cv-note">Send your CV to <a href="mailto:hr@swetallogistics.com">hr@swetallogistics.com</a></p>'
 elif i==17:
  section=f'''<div class="split"><div><small>Nagpur office</small><h2>Get in touch</h2><div class="contact-list">{contact}</div></div><form id="contact" action="{data['endpoint']}" method="post"><label>Name<input name="name" autocomplete="name" required></label><label>Work email<input type="email" name="email" required></label><label>Phone<input type="tel" name="phone" required pattern="[+0-9 ()\\-]{{7,22}}"></label><label>Company<input name="company"></label><label>Message<textarea name="message"></textarea></label><div class="form-actions"><button class="btn">Send enquiry {arrow_svg}</button><button type="button" class="btn-ghost" id="email">Open in email app {arrow_svg}</button></div><output role="status"></output></form></div><iframe loading="lazy" title="Swetal Logistics, Mahalgaon" src="https://www.google.com/maps?q=Swetal+Logistic+Mahalgaon+Nagpur&amp;output=embed"></iframe>'''
 else:
  section+=rows(details[i])
  if i==4:section+='<div class="sec-head sub"><div><h2>Project history</h2></div></div>'+''.join('<article>'+esc(record)+'</article>' for record in data['track'])+partners_html.replace('class="partners"','class="partners partners-inline"')+reviews_all
  for j,f in enumerate(films.get(i,[])):section+=f'<button class="btn film-btn" data-film="{f}">▶ Watch film {j+1 if len(films[i])>1 else ""}</button> '
  section+='<div class="sec-head sub"><div><h2>Explore more</h2></div></div>'+explore_cards(i)
 extra_bottom=(partners_html+reviews_home) if i==0 else ''
 cta=f'<aside class="cta-band"><div><small>Dispatch &amp; enquiries</small><h2>Plan your shipment</h2><p>16 Km Stone, NH-53, Bhandara Road, Nagpur &nbsp;·&nbsp; <a href="tel:+919822202660">+91 98222 02660</a></p></div><a class="btn" href="/contacts">Talk to our team {arrow_svg}</a></aside>' if i!=17 else ''
 preload='<link rel="preload" as="image" href="/assets/mukund-group-logo.png" fetchpriority="high"><link rel="preload" as="image" href="/assets/warehouse-hall.webp" fetchpriority="high">' if i==0 else ''
 write(paths[i],title,desc,body+'<section id="services">'+section+'</section>'+extra_bottom+cta,preload)
not_found='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Page not found | Swetal Logistics</title></head><body><h1>Page not found</h1><a href="/home">Return to Swetal Logistics</a></body></html>'
if base_path:
 not_found=not_found.replace('href="/','href="'+base_path+'/')
(out/'404.html').write_text(not_found)
sitemap_urls=[canonical_url(path) for path,_,_ in data['meta']]
sitemap_urls.extend(canonical_url('/blog/'+post[0]) for post in data['posts'])
sitemap='''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
'''+''.join(f'  <url><loc>{xml_esc(url)}</loc></url>\n' for url in sitemap_urls)+'''</urlset>
'''
(out/'sitemap.xml').write_text(sitemap)
(out/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {site_url}/sitemap.xml\n')
(out/'_headers').write_text('''/*
  Cache-Control: public, max-age=0, must-revalidate

/assets/*
  Cache-Control: public, max-age=86400
''')
