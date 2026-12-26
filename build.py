from pathlib import Path
from html import escape as esc
from urllib.parse import quote
from xml.sax.saxutils import escape as xml_esc
import hashlib,json,os,re,shutil
css_ver=hashlib.sha1(Path('site.css').read_bytes()).hexdigest()[:8]
js_ver=hashlib.sha1(Path('site.js').read_bytes()).hexdigest()[:8]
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
if (Path('assets')/'gallery').is_dir():
 (out/'assets'/'gallery').mkdir(parents=True,exist_ok=True)
 for f in (Path('assets')/'gallery').iterdir():
  if f.suffix in ('.webp','.png'):shutil.copy2(f,out/'assets'/'gallery')
if (Path('assets')/'posters').is_dir():
 (out/'assets'/'posters').mkdir(parents=True,exist_ok=True)
 for f in (Path('assets')/'posters').iterdir():
  if f.suffix in ('.webp','.png'):shutil.copy2(f,out/'assets'/'posters')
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
footer=f'''<footer><div>{logo}<p>A Mukund Group company delivering warehousing, private rail siding and road transport from Nagpur.</p><a class="ext" href="https://www.linkedin.com/showcase/swetal-logistics/">LinkedIn {arrow_svg}</a><a class="ext" href="https://mukundainfraventures.in/">Real estate {arrow_svg}</a></div><div><b>Company</b>{''.join(map(link,company+[15,16]))}</div><div><b>Services</b>{''.join(map(link,services+[13]))}</div><div><b>Contact</b>{contact}<a class="ext" href="/contacts">Send an enquiry {arrow_svg}</a></div><div class="footer-bottom"><span>© 2026 Swetal Logistics · A Mukund Group Company</span><span>ISO 9001 · ISO 14001 · ISO 45001 Certified</span></div></footer>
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
 image_url=site_url+'/assets/infrastructure.webp'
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
 body_cls='' if path=='/home' else ' class="inner-page"'
 html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{esc(canonical)}"><meta property="og:type" content="website"><meta property="og:site_name" content="Swetal Logistics"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(canonical)}"><meta property="og:image" content="{esc(image_url)}"><meta property="og:image:alt" content="Swetal Logistics warehouse in Nagpur"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{esc(image_url)}"><link rel="icon" href="/assets/logo.png">{structured_data}{preload}{fonts}<link rel="stylesheet" href="/site.css?v={css_ver}"><script defer src="/site.js?v={js_ver}"></script></head><body{body_cls} data-base-path="{esc(base_path)}" data-media-base="{esc(media_base_url)}">{intro}{header}<main>{body}</main>{footer}</body></html>'''
 if base_path:
  html=re.sub(r'((?:href|src|poster)=")/',lambda match:match.group(1)+base_path+'/',html)
 file=out/path.strip('/')/'index.html'
 file.parent.mkdir(parents=True,exist_ok=True)
 file.write_text(html)
 if path=='/home':(out/'index.html').write_text(html)
def hero(title,img,label,lead='',jumps=''):
 lead_html=f'<p class="mh-lead">{esc(lead)}</p>' if lead else ''
 jump_html=f'<nav class="mh-jumps" aria-label="On this page">{jumps}</nav>' if jumps else ''
 return f'<section class="hero mono-hero"><div class="mh-copy"><div class="mh-crumb"><a href="/home">Home</a><span>/</span><em>{esc(label)}</em></div><h1>{esc(title)}</h1>{lead_html}{jump_html}</div><figure class="mh-media"><img src="/assets/{img}.webp" alt="{esc(title)}" fetchpriority="high" decoding="sync"><figcaption><span>NH-53 · 16 KM STONE</span><span>NAGPUR · 441202</span></figcaption></figure></section>'
def spine_page(kpis,content,has_videos=False,has_gallery=False):
 kpi_html=''.join(f'<div class="sp-kpi"><strong>{esc(val)}</strong><span>{esc(lbl)}</span></div>' for val,lbl in kpis)
 nav_items=['<a href="#overview">Overview</a>']
 if has_videos:nav_items.append('<a href="#videos">Videos</a>')
 if has_gallery:nav_items.append('<a href="#gallery">Gallery</a>')
 nav_items.append(f'<a class="sp-cta" href="/contacts">Enquire {arrow_svg}</a>')
 return f'<div class="page-spine"><aside class="spine-rail"><div class="sp-kpis">{kpi_html}</div><nav class="sp-nav" aria-label="Section links">{"".join(nav_items)}</nav></aside><div class="spine-main" id="overview">{content}</div></div>'
def rows(items):
 return '<div class="ed-list">'+''.join(f'<div class="ed-row"><span class="ed-idx">{idx:02d}</span><h3>{esc(k)}</h3><p>{esc(v)}</p></div>' for idx,(k,v) in enumerate(items,1))+'</div>'
details={
1:[
 ('Mukund Group','Swetal Logistics — a venture of the Mukund Group (Nagpur) — brings warehousing, private railway siding and road transport together at Mahalgaon. Cargo moves from railway rake into covered or open storage and out by truck from the same site.'),
 ('Group companies','Anandam Warehouse and Logistics Infrastructures Pvt. Ltd., Shreyas Associates and Swetal Enterprises operate together under the Swetal Logistics brand.'),
 ('Multimodal capabilities','Warehousing with real-time inventory tracking, road transport for flexible last-mile delivery, direct rail connectivity on the Bombay–Howrah main line, plus sea and air freight coordination for international cargo.'),
 ('Quality & certifications','Certified under ISO 9001 (quality management), ISO 14001 (environmental management) and ISO 45001 (occupational health and safety).'),
],
2:[
 ('Late Shri Mukund Bhai Ved','“A true legacy is not built in years, but in values that live on through generations.” Founder of the Mukund Group and Swetal Logistics, he built a respected family enterprise in Nagpur guided by integrity, fairness and hard work.'),
 ('Next generation leadership','His legacy continues through Shailesh Ved (Managing Director), Paresh Ved (Managing Director) and Dharmesh Ved (Managing Director), alongside the third generation — Sukesh Ved, Vrajesh Ved and Krupesh Ved — expanding into new sectors with modern innovation.'),
 ('From steel trading to distribution','Began with iron and steel trading, evolved into a reputed manufacturer of structural and reinforcement steel (BIS, DGSD and PGCL certified), forged a strategic alliance as Consignment Agent for Tata Steel, and developed an ultra-modern hub stockyard serving western and southern India.'),
 ('Community work','Having experienced hardship as a child, he supported eye hospitals, temples, schools, old-age homes and a shelter for cows — believing that business is about making lives better, not just profits.'),
],
3:[
 ('CII SCALE Award (2024)','Supply chain and logistics excellence recognition awarded by the Confederation of Indian Industry.'),
 ('Tata Steel Best Vendor Service Award','Recognised for Nagpur steel stockyard operations in 2016 and awarded Best Vendor Service Award for 2017–18.'),
 ('ISO Management Systems','ISO 9001 for quality management, ISO 14001 for environmental management and ISO 45001 for occupational health and safety.'),
],
4:[
 ('SAIL & Tata Steel','35 lakh tonnes transported.'),
 ('CONCOR','1,00,000 TEUs handled.'),
 ('Steel logistics','5,000+ steel rakes handled.'),
 ('Auto spare parts (since 2006)','₹800 Crores of construction machinery spare parts warehoused.'),
],
5:[
 ('Diamond Crossing hub','Positioned at the geographical heart of India, Nagpur connects the country’s east–west and north–south corridors for faster, lower-cost national distribution.'),
 ('Road connections','NH-44 links north and south India. NH-53 (Bhandara Road) links east and west India, with 24 to 30 hour road transit to Mumbai, Delhi, Kolkata and Chennai.'),
 ('Rail access','Direct connection to the Bombay–Howrah main line via Swetal’s private railway siding lets consignments transfer seamlessly between rail, storage and road.'),
],
6:[(n,r+' · '+b) for n,r,b in data['team']]+[
 ('Warehouse & Inventory Team','Skilled professionals ensuring safe storage, organization, inventory accuracy and timely cargo handling.'),
 ('Engineering & Maintenance Team','Technical experts maintaining cranes, forklifts, weighbridges, vehicles and operational systems for peak reliability.'),
 ('Operations & Planning Team','Coordinating routes, rake schedules and resources for smooth, predictable dispatches.'),
 ('Customer Support & Delivery Team','Dedicated drivers and support staff ensuring safe, transparent and on-time transportation.'),
],
7:[
 ('Open yards','Spacious open yards suitable for containers, construction materials, heavy machinery and oversized bulk cargo. Includes secure boundary fencing, 24/7 surveillance & access control, and heavy-duty loading/unloading zones.'),
 ('Covered warehousing','Enclosed, dust-proof warehouses with racking and pallet systems for electronics, FMCG, automotive spare parts and pharmaceuticals, plus climate-control options and inventory management & tracking.'),
 ('Park scale','1.5 million sq. ft. of combined open and covered warehousing on NH-53, Bhandara Road, supported by an 8,000 sq. ft. furnished admin office and six electronic weighbridges (60–100 MT).'),
],
8:[
 ('Shreyas Associates (Est. 1994)','An award-winning, ISO-certified leader in road logistics, transportation, material/rake handling and supply chain management serving Tata Steel, JSW, JSPL, Deepak Fertilizers, Smart Chem, Tata-Hitachi, ThyssenKrupp and Sunflag Steel.'),
 ('Fleet capacity','Over 300 owned vehicles and 410 attached vehicles, including trailers rated for 27–42 tonnes, Taurus trucks (20–30 tonnes), specialized well-bed trailers for body panels, and LNG trailers for lower-emission transport.'),
 ('GPS-enabled freight & rake handling','Real-time GPS-tracked fleet moving raw materials and finished goods between plants and distribution hubs, paired with experienced manpower for bulk rake loading and unloading.'),
 ('Supporting infrastructure','Backed by 1M+ sq. ft. of covered warehouses for bagged cargo, 2M+ sq. ft. of open storage for bulk materials, 350+ acres of industrial land and private railway sidings around Nagpur.'),
],
9:[
 ('EOT Cranes (5 to 45 Tons)','High-capacity overhead cranes for lifting steel coils, heavy containers and industrial goods across wide warehouse spans.'),
 ('Forklifts (3 to 5 Tons)','Versatile forklifts managing palletized goods and streamlining dock loading and unloading with high maneuverability.'),
 ('Reach Trucks','Extended lift height and reach for high stacking in narrow aisles, maximizing vertical warehouse storage.'),
 ('Stacker Cranes','Automated 400-bin stacker crane system for high-bay warehousing, boosting storage density and picking speed.'),
 ('Dock Levelers & BT Lifts','Heavy-duty dock levelers bridging loading docks and trucks safely across varying heights, plus 15 BT lifts for compact internal movement.'),
],
10:[
 ('Direct Indian Railways connection','Privately owned and operated railway siding in Nagpur directly connected to the Bombay–Howrah main line for rake loading and unloading without third-party intervention.'),
 ('Faster turnaround & lower cost','Streamlined unloading reduces transit delays, demurrage charges and double handling for steel and bulk cargo.'),
 ('Rail to warehouse & road','Cargo unloaded at the siding transfers directly into our steel stockyard, covered sheds or open yards and leaves onward by truck through the same team.'),
],
11:[
 ('5,000 MT capacity · 6 chambers','Temperature- and humidity-controlled cold storage across six advanced chambers designed to preserve food grains, spices and dry fruits.'),
 ('Conveyor & automation systems','Conveyor-based loading and unloading cuts handling time, supported by modern cooling and electrical automation for consistent temperature control.'),
 ('Dry warehouse & packhouse','Supplementary ventilated dry warehousing plus packhouse facilities for sorting, grading, packaging and dispatch.'),
],
12:[
 ('Inbound & contract logistics','Coordinate procurement, supplier consolidation and deliveries into the warehouse alongside in-plant material movement.'),
 ('Smart warehousing & fleet','Technology-backed inventory tracking, GPS fleet management and dispatch planning tailored to customer orders.'),
 ('Analytics & visibility','Performance reporting and supply chain tracking across storage, rail handling and onward distribution.'),
],
13:[
 ('Storage & weighing','1.5 million sq. ft. of covered/open warehousing, an 8,000 sq. ft. furnished admin office, and six electronic weighbridges (60–100 MT).'),
 ('Heavy lifting equipment','EOT cranes (5–45 tons), truck-mounted cranes (8–70 tons), Farhana cranes (8–12 tons), 15 BT lifts, 7 forklifts, reach trucks and a 400-bin stacker crane.'),
 ('Racking & power systems','Cantilever and boltless racking, 11 KVA HT line (323 KW capacity), 2×250 KVA diesel generators and a 600 KW solar power plant.'),
],
14:[
 ('Solar power (600 KW)','On-site solar panels generate clean renewable electricity for warehouse operations and lower energy costs.'),
 ('Energy-efficient cold chain & rail shift','Low-energy cold storage systems, shifting bulk freight from road to rail, smart route optimization and ongoing EV/automation initiatives cut emissions.'),
 ('Plantation & ESG governance','Regular tree-planting drives, local job creation, workplace safety, reduced plastic waste and transparent sustainability reporting.'),
],
18:[
 ('Contract logistics','Consolidate stock from multiple suppliers, store by product category and coordinate regional deliveries across central India from Nagpur.'),
 ('Industries served','Steel, construction, agriculture, retail, chemicals, paints, tools and pharmaceuticals. Handling automotive spare parts since 2006 (₹800 Cr handled).'),
],
19:[
 ('From rake to dispatch','Steel moves straight from the private railway siding to the stockyard by EOT cranes (up to 45 tons), with onward road dispatch handled by our own fleet.'),
 ('Tata Steel recognition','Recognised by Tata Steel in 2016 and awarded the Best Vendor Service Award for 2017–18. Over 5,000 steel rakes handled.'),
],
20:[
 ('Regional distribution','Hold inventory in Nagpur, process orders accurately and dispatch stock to distributors across Vidarbha and central India.'),
],
}
films={
 7:[('Swetal','Warehouse & park overview')],
 8:[('suraksh','Road transport & safety fleet')],
 9:[('Swetal','Warehouse material handling'),('bytrain','Train rake & crane handling')],
 10:[('Kanhan-railway','Kanhan private railway siding'),('bytrain-update','Rail rake unloading update'),('railway-update','Private railway operations')],
}
galleries={
 1:[('about-iso','ISO 9001, 14001 & 45001 certifications'),('wh-6','Swetal Logistics park exterior'),('infra-fert','Industrial warehousing bay')],
 2:[('founder-award','Tata Steel recognition for the Nagpur yard'),('founder-ngo','Mukund Group community & NGO work')],
 3:[('award-1','Award recognition ceremony'),('award-2','Industry & vendor service award'),('award-3','Excellence recognition')],
 7:[('wh-1','Open warehousing yard'),('wh-2','Heavy cargo storage yard'),('wh-3','Covered warehouse racking'),('wh-4','Warehouse loading zone'),('wh-5','Pallet & industrial storage'),('wh-6','Park exterior on NH-53')],
 8:[('trans-1','Shreyas Associates highway fleet'),('trans-2','Road freight & trailer dispatch'),('trans-3','Cargo loading operation'),('trans-4','Heavy material loading'),('trans-6','Commercial transport fleet')],
 9:[('mat-1','EOT overhead crane handling'),('mat-2','Warehouse forklift operations'),('mat-3','High-bay stacker crane'),('mat-4','Heavy material yard handling')],
 10:[('rail-1','Private railway siding track'),('rail-2','Railway rake placement'),('rail-3','Direct rail-to-yard loading'),('rail-4','Siding track infrastructure')],
 11:[('cold-1','Temperature-controlled chamber'),('cold-2','Cold storage racking aisle'),('cold-3','Cooling & ventilation bay'),('cold-4','Bulk grain & spice storage')],
 12:[('wh-3','Smart warehouse racking'),('trans-1','Connected fleet operations'),('rail-2','Multimodal rail integration')],
 13:[('infra-fert','Bulk & covered storage bay'),('infra-panel','Well-bed panel transport trailer'),('mat-1','Overhead EOT crane'),('mat-3','400-bin stacker crane')],
 14:[('sus-solar','600 KW solar power plant'),('sus-plant','Green plantation around the park'),('cold-3','Energy-efficient cold storage')],
 18:[('wh-3','Racked 3PL inventory'),('trans-1','Regional fleet dispatch'),('rail-2','Rail-linked consolidation')],
 19:[('rail-1','Steel rake unloading siding'),('mat-1','Overhead crane coil lifting'),('wh-1','Steel stockyard bay')],
 20:[('wh-5','Distributor stock holding'),('trans-3','Order loading & dispatch'),('wh-6','Nagpur central hub')],
}
def render_gallery(i):
 items=galleries.get(i,[])
 if not items:return ''
 cls='contact-sheet feat-first' if len(items)>=4 else 'contact-sheet'
 figs=''.join(f'<figure class="cs-item"><div class="cs-img"><img loading="lazy" src="/assets/gallery/{slug}.webp" alt="{esc(cap)}"></div><figcaption><span>{idx:02d}</span>{esc(cap)}</figcaption></figure>' for idx,(slug,cap) in enumerate(items,1))
 return f'<div class="mono-head" id="gallery"><small>Site photographs</small><h2>Inside operations</h2></div><div class="{cls}">{figs}</div>'
def render_videos(i):
 items=films.get(i,[])
 if not items:return ''
 base_media=media_base_url or '/assets'
 cls='cinema-grid feat-lead' if len(items)==3 else ('cinema-grid solo' if len(items)==1 else 'cinema-grid')
 cards_v=''.join(f'<figure class="cin-card"><video controls preload="none" playsinline poster="/assets/posters/{slug}.webp" src="{base_media}/{slug}.mp4"></video><figcaption><span>{idx:02d}</span>{esc(cap)}</figcaption></figure>' for idx,(slug,cap) in enumerate(items,1))
 return f'<section class="cinema-band" id="videos"><div class="mono-head light"><small>Operations in action</small><h2>Facility footage</h2></div><div class="{cls}">{cards_v}</div></section>'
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
 cards_html=''.join(
  f'<article class="stack-card" style="--i:{idx}"><div class="stack-copy"><div class="stack-top"><span>{idx+1:02d} · {esc(t["meta"].split(" · ")[-1])}</span><time>{esc(t["date"])}</time></div><blockquote>“{esc(t["quote"])}”</blockquote></div><div class="stack-person"><img loading="lazy" src="/assets/testimonials/{esc(t["image"])}" alt="{esc(t["name"])}" width="110" height="110"><div><strong>{esc(t["name"])}</strong><span>{esc(t["meta"])}</span></div></div></article>'
  for idx,t in enumerate(items)
 )
 more=f'<div class="stack-more"><a class="btn-ghost" href="/experience#reviews">Read all {len(data["testimonials"])} reviews {arrow_svg}</a></div>' if more_link else ''
 return f'<section class="reviews stack-section" id="reviews" aria-label="Client reviews"><div class="sec-head"><div><small>Client feedback</small><h2>What our clients say</h2></div><p>Notes from Tata Steel, Jindal Steel &amp; Power and Indian Railways leaders who visited our Nagpur park.</p></div><div class="stack-wrap">{cards_html}</div>{more}</section>'
reviews_home=render_reviews(data['testimonials'][:6],more_link=True)
reviews_all=render_reviews(data['testimonials'],inline=True)
for i,(slug,title,desc) in enumerate(data['meta']):
 jumps_list=['<a href="#overview">Overview</a>']
 if i in films:jumps_list.append('<a href="#videos">Videos</a>')
 if i in galleries:jumps_list.append('<a href="#gallery">Gallery</a>')
 body=hero(names[i],images[i],'Services' if i in services else 'Swetal Logistics',desc if i!=17 else 'Reach our Nagpur operations desk for warehousing, rail siding and fleet dispatch.', ''.join(jumps_list) if i not in (0,2,15,16,17) else '')
 section=''
 if i==0:
  body=f'''<section class="hero home" aria-label="Swetal Logistics highlights">
  <img class="bg active" src="/assets/road.webp" alt="Road transportation fleet on highway" fetchpriority="high" decoding="sync">
  <img class="bg" src="/assets/warehouse-bg.webp" alt="Open and covered warehousing in Nagpur" decoding="async">
  <img class="bg" src="/assets/railwaysiding.webp" alt="Private railway siding in Nagpur" decoding="async">
  <div class="intro">
   <small>Nagpur · India</small>
   <h1>Moving India<br>from its <em>centre.</em></h1>
   <p>Warehousing, road transport and private rail access at one logistics park in Nagpur.</p>
   <div class="actions"><a href="#services" class="btn">Explore services {diag_svg}</a><button type="button" data-film="Swetal"><b>▶</b> Watch film</button></div>
  </div>
  <div class="rail">
   <button type="button" aria-label="Previous slide">←</button>
   <button type="button" aria-label="Next slide">→</button>
   <span id="count">01 / 03</span>
   <a id="feature" href="/transportation">Road transportation {arrow_svg}</a>
   <button type="button" id="pause" aria-label="Pause slideshow">Ⅱ</button>
  </div>
 </section>
  <div class="facts"><div><strong>1.5M sq ft</strong><small>Warehousing park</small></div><div><strong>30+ years</strong><small>Operating since 1994</small></div><div><strong>5,000+</strong><small>Steel rakes handled</small></div><div><strong>700+</strong><small>Owned &amp; attached fleet</small></div></div>
  <section class="founder"><div class="founder-pic"><img src="/assets/founder-1__sharpen.webp" alt="Late Shri Mukund Bhai Ved, founder of Mukund Group and Swetal Logistics" width="852" height="904" loading="lazy"></div><div><small>Our founder · Mukund Group</small><h2>Late Shri Mukund Bhai Ved</h2><p>The founder of Mukund Group built a family enterprise in Nagpur rooted in iron and steel trading, reliability and community service. Today the next generation carries that legacy forward across warehousing, private rail handling and road transport.</p><a class="btn" href="/founder">Read his story {arrow_svg}</a></div></section>'''
  section='<div class="svc-split"><aside class="svc-aside"><small>Our capabilities</small><h2>Logistics services</h2><p>Storage, private rail siding and fleet dispatch run from one integrated park on Bhandara Road, Nagpur.</p><a class="btn" href="/contacts">Plan a shipment '+arrow_svg+'</a></aside>'+cards(services,indexed=True)+'</div><div class="sec-head sub"><div><small>Inside Swetal</small><h2>Group &amp; location</h2></div></div>'+cards([1,13,5])
 elif i==2:
  body=hero(names[i],'infrastructure','Mukund Group',desc,'<a href="#story">Story</a><a href="#wisdom">Wisdom</a><a href="#timeline">1970–Today</a>')
  section=f'''<div class="page-spine founder-spine">
   <aside class="spine-rail founder-rail">
    <div class="founder-pic"><img src="/assets/founder-1__sharpen.webp" alt="Late Shri Mukund Bhai Ved, founder of Mukund Group and Swetal Logistics" width="852" height="904"></div>
    <blockquote class="rail-quote">“True strength is not only in lifting heavy loads, but in uplifting people with honesty and care.”</blockquote>
    <div class="sp-kpis compact">
     <div class="sp-kpi"><strong>1969</strong><span>First step as a steel trader</span></div>
     <div class="sp-kpi"><strong>3 Gen</strong><span>Mukund Group family legacy</span></div>
    </div>
   </aside>
   <div class="spine-main" id="story">
    <div class="mono-head first"><small>Founder’s story</small><h2>Humble beginnings, unbreakable dreams</h2></div>
    <div class="prose-open">
     <p>Some people build companies. A few build legacies. <strong>Late Shri Mukund Bhai Ved</strong> is one of those rare souls whose story touches both the world of business and the world of spirit. As the founder of the Mukund Group and its well-respected logistics wing, Swetal Logistics, he is proof that strong values and persistent hard work can turn even the toughest challenges into shining opportunities.</p>
     <p>Late Shri Mukund Bhai Ved’s life began in difficult conditions. Losing his father while still young, he and his family often struggled just to eat a simple meal. Though he sometimes had to skip breakfast, he never skipped the chance to learn, to work, or to dream. He accepted small roles with his uncle, working his way up bit by bit until, in 1969, he made his first bold step as a steel trader. All he had was determination and a deep belief in doing the right thing.</p>
    </div>
    <div class="chapter-list">
     <div class="chapter">
      <figure class="ch-media"><img loading="lazy" src="/assets/material.webp" alt="Steel coils stored inside the Swetal Logistics warehouse"></figure>
      <div class="ch-copy"><small>01 · Integrity</small><h3>Building with ethics</h3><p>What sets Mukund Bhai Ved apart is not only his ability to build a successful company but his commitment to honesty. In every deal, he keeps careful records, makes sure that everyone is paid fairly, and always returns what does not belong to him. This attention to ethics is the heart of his success. His partners and customers know him to be a man of his word, and that trust has helped Mukund Group become one of India’s leading names in material handling, warehousing, and logistics.</p></div>
     </div>
     <div class="chapter">
      <figure class="ch-media"><img loading="lazy" src="/assets/gallery/founder-ngo.webp" alt="Late Shri Mukund Bhai Ved at the cow shelter and community initiative"></figure>
      <div class="ch-copy"><small>02 · Community</small><h3>Business with a big heart</h3><p>Late Shri Mukund Bhai Ved’s kindness comes from his own life experience. He knows what it means to live with little, so he gives freely to those who have less. He has donated to eye hospitals and temples, even built a shelter for cows, schools, old age homes, orphanages, and NGOs.</p><p class="ch-pull">“His business isn’t just about profits—it’s about making lives better.”</p></div>
     </div>
     <div class="chapter">
      <figure class="ch-media"><img loading="lazy" src="/assets/gallery/founder-award.webp" alt="Mukund Group and Swetal Logistics recognition ceremony"></figure>
      <div class="ch-copy"><small>03 · Legacy</small><h3>The making of Mukund Group and Swetal Logistics</h3><p>Mukund Group is now a respected leader in the world of steel transport, storage, and logistics. The company collaborates with giant firms such as L&amp;T, NTPC, Tata Steel, and Indian Railways. Swetal Logistics, under Ved’s guidance, is known for speed, safety, and service. The future is bright: plans are set to grow into new fields like food, farming, education, and health care.</p></div>
     </div>
    </div>
    <div class="mono-head" id="wisdom"><small>Guiding principles</small><h2>Wisdom for the next generation</h2></div>
    <div class="wisdom-open">
     <div><span>01</span><p><strong>“Be ready to start at the bottom.”</strong> Do not dream of reaching the top before you know the basics.</p></div>
     <div><span>02</span><p>Whatever you do, <strong>learn with patience, work hard,</strong> and success will follow.</p></div>
     <div><span>03</span><p>Real greatness comes from <strong>staying true to values</strong> and lifting up those around us.</p></div>
    </div>
    <p class="prose-note">Through Late Shri Mukund Bhai Ved’s example, we learn that when you rise honestly and work with heart, every step becomes a lasting achievement.</p>
    <div class="mono-head" id="timeline"><small>Milestones</small><h2>From 1970 to today: a journey of growth and trust</h2></div>
    <ol class="v-timeline">
     <li><strong>1970</strong><p>Swetal began its journey by trading iron and steel, laying the foundation of trust and commitment in the industry.</p></li>
     <li><strong>1980</strong><p>Evolved into a reputed manufacturer of structural and reinforcement steel, achieving BIS, DGSD, and PGCL certifications.</p></li>
     <li><strong>1990</strong><p>Expanded manufacturing capacity with modern facilities to meet growing national demand.</p></li>
     <li><strong>2000</strong><p>Forged a strategic alliance with Tata Steel as Consignment Agent, strengthening supply chain capabilities.</p></li>
     <li><strong>2010</strong><p>Developed an ultra-modern hub stockyard, becoming a key distribution point for Western and Southern India.</p></li>
     <li><strong>2020</strong><p>Ventured into large-scale warehousing, transportation, crane hiring, and logistics for industry leaders like TELCON and Reliance.</p></li>
     <li><strong>TODAY</strong><p>Operating a nationwide logistics network, delivering world-class solutions with efficiency, scale, and innovation.</p></li>
    </ol>
    <div class="ed-callout">
     <small>Continuing the legacy</small>
     <h3>Next generation leadership</h3>
     <p>His legacy continues through Shailesh Ved (Managing Director), Paresh Ved (Managing Director) and Dharmesh Ved (Managing Director), alongside the third generation — Sukesh Ved, Vrajesh Ved and Krupesh Ved — expanding into new sectors with modern innovation.</p>
    </div>
   </div>
  </div>
  <div class="sec-head sub"><div><h2>Explore more</h2></div></div>{explore_cards(i)}'''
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
  spine_kpis={
   1:[('1994','Operating since'),('3','Group companies'),('ISO','9001 · 14001 · 45001'),('NH-53','Mahalgaon, Nagpur')],
   3:[('2024','CII SCALE Award'),('2017–18','Tata Steel Best Vendor'),('2016','Nagpur yard honour'),('ISO','9001 · 14001 · 45001')],
   4:[('35L MT','SAIL & Tata Steel'),('1L TEUs','CONCOR handled'),('5,000+','Steel rakes'),('₹800 Cr','Auto spares since 2006')],
   5:[('NH-44','North–South axis'),('NH-53','East–West axis'),('24–30 hrs','To India’s metros'),('Zero Mile','Central India hub')],
   6:[('30+ yrs','Leadership experience'),('Nagpur','Headquarters'),('24/7','Yard & dispatch ops')],
   7:[('1.5M sq ft','Total warehousing'),('1M sq ft','Covered sheds'),('2M sq ft','Open bulk yards'),('6','Electronic weighbridges')],
   8:[('710+','Owned & attached fleet'),('3.5M+ MT','Vidarbha since 2015'),('10.2M MT','National since 2015'),('12,600+','Rakes in 20 years'),('1994','Trusted since')],
   9:[('5–45 T','EOT overhead cranes'),('3–5 T','Forklift capacity'),('400-bin','Automated stacker'),('15','BT lifts in fleet'),('6','Weighbridges')],
   10:[('Direct','Indian Railways link'),('Main Line','Bombay–Howrah'),('Zero','Third-party delays'),('NH-53','Direct to yard')],
   11:[('5,200 MT','Cold storage capacity'),('6','Advanced chambers'),('0°C–12°C','Temp control'),('50,000 sq ft','Dry warehouse annex'),('24/7','CCTV & fire safety')],
   12:[('4','Core pillars'),('GPS','Tracked dispatch'),('3PL','Integrated Nagpur hub'),('ISO','Certified systems')],
   13:[('1.5M sq ft','Covered & open park'),('8,000 sq ft','Admin office'),('600 KW','Solar power plant'),('323 KW','HT line + 2×250 KVA DG')],
   14:[('600 KW','On-site solar plant'),('Rail Shift','Lower road emissions'),('LED / EV','Green logistics drive'),('ESG','Plantation & safety')],
   18:[('1.5M sq ft','3PL warehouse space'),('60,000+','SKUs managed'),('400-bin','Stacker crane'),('24–30 hrs','Metro reach'),('ISO','9001 · 14001 · 45001')],
   19:[('5,000+','Steel rakes handled'),('35 lakh','Tonnes SAIL & Tata'),('77 lakh','Tonnes C&F handled'),('5–45 T','EOT cranes'),('6','Weighbridges')],
   20:[('Vidarbha','Core distribution zone'),('Central India','Next-day reach'),('C&F / CFA','Full stock handling'),('ISO','Quality processes')],
  }
  custom_pages={
   8:f'''
   <div class="mono-head first"><small>What we move</small><h2>Four core transport capabilities</h2></div>
   <div class="ed-list">
    <div class="ed-row"><span class="ed-idx">01</span><h3>Inward &amp; outward plant transportation</h3><p>Fleet of GPS-enabled trucks ensuring fast and reliable truck transport of raw materials and finished goods to and from plants and factories.</p></div>
    <div class="ed-row"><span class="ed-idx">02</span><h3>Material handling &amp; rake management</h3><p>Efficient rake handling with experienced manpower and equipment for bulk material loading and unloading.</p></div>
    <div class="ed-row"><span class="ed-idx">03</span><h3>Secure storage for bagged &amp; bulk materials</h3><p>1M+ sq. ft. of covered warehouses and 2M+ sq. ft. of open yards for fertilizers, sugar, steel, and other bulk cargo.</p></div>
    <div class="ed-row"><span class="ed-idx">04</span><h3>Customized supply chain optimization</h3><p>End-to-end solutions designed to optimize costs, improve turnaround time, and streamline logistics operations nationally.</p></div>
   </div>
   <figure class="spread-photo"><img loading="lazy" src="/assets/gallery/trans-6.webp" alt="Swetal Logistics Tata Prima LNG fleet handover"><figcaption>Eco-friendly LNG trailer induction — part of Swetal Logistics’ 710+ owned and attached highway fleet.</figcaption></figure>
   <div class="mono-head"><small>Fleet &amp; track record</small><h2>Capacity backed by three decades</h2></div>
   <div class="two-col-ledger">
    <div>
     <h4>Fleet &amp; facilities</h4>
     <ul class="hair-list">
      <li>300+ owned and 410 attached vehicles — trailers (27–42 tonnes) &amp; Taurus trucks (20–30 tonnes).</li>
      <li>Specialized well-bed trailers for transporting sensitive materials like body panels.</li>
      <li>1 million sq. ft. of covered warehouses for bagged cargo.</li>
      <li>2 million sq. ft. of open storage space for bulk materials.</li>
      <li>350+ acres of open industrial land with private railway sidings in and around Nagpur.</li>
      <li>Investment in LNG trailers for eco-friendly transportation.</li>
     </ul>
    </div>
    <div>
     <h4>Proven track record</h4>
     <ul class="hair-list">
      <li><strong>3.5+ million MT</strong> transported locally in Vidarbha since 2015.</li>
      <li><strong>10.2 million MT</strong> transported nationally since 2015.</li>
      <li><strong>12,600+ railway rakes</strong> handled over the past 20 years.</li>
      <li>Trusted by major corporations <strong>since 1994</strong>, known across Nagpur for reliability and innovation.</li>
     </ul>
     <figure class="inline-photo"><img loading="lazy" src="/assets/gallery/trans-3.webp" alt="Forklift loading cargo into transport truck"></figure>
    </div>
   </div>''',
   9:f'''
   <div class="mono-head first"><small>Equipment catalog</small><h2>Machinery built for heavy tonnage &amp; high bays</h2></div>
   <div class="mag-list">
    <article class="mag-row"><figure><img loading="lazy" src="/assets/gallery/mat-1.webp" alt="Overhead EOT crane inside Swetal warehouse"></figure><div class="mag-copy"><strong>5–45 T</strong><h3>EOT Cranes</h3><p>High-capacity EOT cranes for efficient overhead lifting. Ideal for handling heavy containers and industrial goods across expansive warehouse spans.</p></div></article>
    <article class="mag-row rev"><figure><img loading="lazy" src="/assets/gallery/mat-2.webp" alt="Godrej forklift operating inside warehouse"></figure><div class="mag-copy"><strong>3–5 T</strong><h3>Forklifts</h3><p>Versatile forklifts designed to manage palletized goods and streamline loading and unloading at docks or storage areas with high maneuverability.</p></div></article>
    <article class="mag-row"><figure><img loading="lazy" src="/assets/gallery/mat-3.webp" alt="Automated high-bay stacker crane aisle"></figure><div class="mag-copy"><strong>HIGH-BAY</strong><h3>Stacker Cranes</h3><p>Fully automated stacker cranes for high-bay warehousing systems. Enhances storage density and operational speed in vertical racking systems.</p></div></article>
    <article class="mag-row rev"><figure><img loading="lazy" src="/assets/gallery/wh-3.webp" alt="Narrow aisle racking for reach truck operations"></figure><div class="mag-copy"><strong>VERTICAL</strong><h3>Reach Trucks</h3><p>Designed for high stacking in narrow aisles. Reach trucks offer extended lift height and reach capabilities, optimizing vertical warehouse storage.</p></div></article>
    <article class="mag-row"><figure><img loading="lazy" src="/assets/gallery/mat-4.webp" alt="Heavy steel coils and dock loading bay"></figure><div class="mag-copy"><strong>DOCK BAY</strong><h3>Dock Levelers</h3><p>Heavy-duty dock levelers provide a bridge between loading docks and trucks, ensuring safe and level loading operations across varying truck heights.</p></div></article>
    <article class="mag-row rev"><figure><img loading="lazy" src="/assets/gallery/wh-5.webp" alt="Palletized warehouse storage for BT lift handling"></figure><div class="mag-copy"><strong>15 UNITS</strong><h3>BT Lifts</h3><p>Compact and reliable BT lifts for smooth movement of goods within close quarters — ideal for short-distance operations and light materials.</p></div></article>
   </div>
   <p class="prose-note">Supported by six electronic weighbridges (60–100 MT) for accurate weighing of incoming and outgoing loads.</p>''',
   10:f'''
   <div class="mono-head first"><small>Direct Indian Railways connection</small><h2>Rake handling with no third party in between</h2></div>
   <p class="prose-lead">Our privately owned and operated railway siding in Nagpur connects directly to the Indian Railways network — allowing direct rake unloading and loading without third-party intervention. Rakes unloaded here move straight into our <a href="/steel-stockyard-nagpur">Steel Stockyard</a> or <a href="/warehouse">Warehouse</a> on NH-53, Bhandara Road.</p>
   <figure class="spread-photo"><img loading="lazy" src="/assets/gallery/rail-1.webp" alt="Private railway siding track in Nagpur"><figcaption>Direct siding track infrastructure linked to the Bombay–Howrah Main Line.</figcaption></figure>
   <div class="ed-list">
    <div class="ed-row"><span class="ed-idx">01</span><h3>Faster turnaround</h3><p>Streamlined loading and unloading ensures faster delivery schedules without waiting for public terminal slots.</p></div>
    <div class="ed-row"><span class="ed-idx">02</span><h3>Cost effective</h3><p>Minimized transit and demurrage charges for bulk transport through direct in-house rake handling.</p></div>
    <div class="ed-row"><span class="ed-idx">03</span><h3>Strategic location</h3><p>Connected directly to the Bombay–Howrah Main Line at the geographical centre of India.</p></div>
   </div>
   <div class="dark-strip">
    <small>Operational standards</small>
    <ul class="strip-points">
     <li>Dedicated siding for seamless rake operations</li>
     <li>Reduced handling time &amp; transit delays</li>
     <li>Secure, compliant &amp; well-supervised yard</li>
     <li>Direct link to steel stockyard &amp; warehouses</li>
    </ul>
   </div>''',
   11:f'''
   <div class="mono-head first"><small>Preservation standard</small><h2>Temperature &amp; humidity built for grains, spices &amp; dry fruits</h2></div>
   <div class="tri-rule">
    <div><span>01</span><h3>Natural preservation</h3><p>Preserves freshness using energy-efficient cooling and humidity control systems.</p></div>
    <div><span>02</span><h3>Moisture balanced</h3><p>Maintains natural moisture levels ensuring product integrity and longer shelf life.</p></div>
    <div><span>03</span><h3>Safe &amp; certified</h3><p>Complies with food safety and hygiene standards, ideal for sensitive perishables.</p></div>
   </div>
   <div class="mono-head"><small>Facility specifications</small><h2>Seven integrated cold-chain modules</h2></div>
   <div class="thumb-index">
    <div class="ti-row"><span class="ed-idx">01</span><div class="ti-copy"><h3>Storage capacity</h3><p>5,200 MT capacity across 6 advanced chambers with automated temperature control ranging from 0°C to 12°C.</p></div><figure><img loading="lazy" src="/assets/gallery/cold-1.webp" alt="Cold storage chambers holding grains and spices"></figure></div>
    <div class="ti-row"><span class="ed-idx">02</span><div class="ti-copy"><h3>Automated conveyor system</h3><p>Conveyor-based loading and unloading enhances efficiency and reduces manual handling time.</p></div><figure><img loading="lazy" src="/assets/gallery/cold-2.webp" alt="Automated conveyor and cold racking aisle"></figure></div>
    <div class="ti-row"><span class="ed-idx">03</span><div class="ti-copy"><h3>Fully automated technology</h3><p>Latest cooling and electrical automation ensures precise temperature control and reduced spoilage risk.</p></div><figure><img loading="lazy" src="/assets/gallery/cold-3.webp" alt="Cooling and electrical automation unit"></figure></div>
    <div class="ti-row"><span class="ed-idx">04</span><div class="ti-copy"><h3>Dry warehouse</h3><p>50,000 sq. ft. ventilated dry warehouse for supplementary storage and packaging needs.</p></div><figure><img loading="lazy" src="/assets/gallery/cold-4.webp" alt="Dry warehouse ventilated bulk storage"></figure></div>
    <div class="ti-row"><span class="ed-idx">05</span><div class="ti-copy"><h3>Packhouse services</h3><p>On-site packhouse facilities for sorting, grading, packaging, and dispatch of products.</p></div><figure><img loading="lazy" src="/assets/gallery/wh-4.webp" alt="On-site packhouse sorting and dispatch bay"></figure></div>
    <div class="ti-row"><span class="ed-idx">06</span><div class="ti-copy"><h3>Refrigerated transportation</h3><p>Dedicated fleet of reefer vans supports cold chain logistics, ensuring freshness during transit.</p></div><figure><img loading="lazy" src="/assets/gallery/trans-2.webp" alt="Refrigerated and highway transport fleet"></figure></div>
    <div class="ti-row"><span class="ed-idx">07</span><div class="ti-copy"><h3>Safety &amp; security</h3><p>24/7 CCTV monitoring, fire safety systems, and controlled access protect stored inventory around the clock.</p></div><figure><img loading="lazy" src="/assets/gallery/wh-6.webp" alt="Secured Swetal Logistics park perimeter"></figure></div>
   </div>''',
   12:f'''
   <div class="mono-head first"><small>Four-pillar execution</small><h2>Planning, storage, sourcing &amp; visibility</h2></div>
   <p class="prose-lead">End-to-end planning and execution of supply chain solutions to suit your operational flow — ensuring efficiency, adaptability, and control at every step. Explore our <a href="/3pl-logistics-nagpur">3PL logistics services in Nagpur</a>.</p>
   <div class="ed-list">
    <div class="ed-row"><span class="ed-idx">01</span><h3>Contract Logistics</h3><p>Efficient inbound, outbound and in-plant logistics operations tailored to your plant cadence.</p></div>
    <div class="ed-row"><span class="ed-idx">02</span><h3>Warehousing</h3><p>Smart storage and inventory control systems spanning open bulk yards and high-bay racks.</p></div>
    <div class="ed-row"><span class="ed-idx">03</span><h3>Procurement</h3><p>Global sourcing and supplier consolidation integrated with inbound dispatch planning.</p></div>
    <div class="ed-row"><span class="ed-idx">04</span><h3>Analytics</h3><p>Data-driven reporting across storage, rail turnaround and onward delivery performance.</p></div>
   </div>
   <figure class="spread-photo"><img loading="lazy" src="/assets/management.webp" alt="Supply chain operations and inventory management"><figcaption>Track, optimize, and scale operations from a single platform — real-time inventory, GPS fleet visibility, and coordinated rake-to-customer flow.</figcaption></figure>''',
   18:f'''
   <div class="mono-head first"><small>One integrated site</small><h2>3PL services we offer from Nagpur</h2></div>
   <div class="link-ledger">
    <a href="/warehouse"><span>01</span><strong>3PL warehouse</strong><p>Open yards and covered sheds with racking</p>{arrow_svg}</a>
    <a href="/material"><span>02</span><strong>Inventory handling</strong><p>60,000+ SKUs, 400-bin stacker crane, reach &amp; pallet trucks</p>{arrow_svg}</a>
    <a href="/private-railway"><span>03</span><strong>Inbound by rail</strong><p>Rakes unloaded directly at our private siding</p>{arrow_svg}</a>
    <a href="/transportation"><span>04</span><strong>Outbound by road</strong><p>Full-load and part-load dispatch across central India</p>{arrow_svg}</a>
    <a href="/cold-storage"><span>05</span><strong>Cold storage</strong><p>Temperature-controlled grains, spices &amp; dry fruits</p>{arrow_svg}</a>
   </div>
   <div class="two-col-ledger">
    <div><h4>Who uses us</h4><p>Steel, construction, retail, agriculture, paints, tools, chemicals and pharmaceuticals. We have warehoused automobile spare parts since 2006 (₹800 Cr handled).</p></div>
    <div><h4>Why run 3PL from Nagpur</h4><p>Where NH-44, NH-53 and NH-47 meet — 24 to 30 hours by road from Mumbai, Delhi, Kolkata and Chennai. <a class="text-link" href="/strategic">See the Nagpur advantage →</a></p></div>
   </div>
   <div class="mono-head"><small>Common answers</small><h2>3PL questions</h2></div>
   <div class="hair-faq">
    <details><summary>What is 3PL?</summary><p>Third-party logistics means handing your storage, handling and transport to a specialist company, which runs them from its own facility with its own staff and equipment. You keep ownership of the goods.</p></details>
    <details><summary>What is the difference between 3PL and 4PL?</summary><p>A 3PL physically stores and moves your goods. A 4PL manages your whole supply chain on your behalf and may hire several 3PLs to do the physical work.</p></details>
    <details><summary>What is the full form of 3PL?</summary><p>3PL stands for third-party logistics.</p></details>
    <details><summary>What is 3PL warehousing?</summary><p>It means storing your goods in a warehouse run by a logistics company, which also handles and dispatches them for you.</p></details>
    <details><summary>Can you receive my goods by rail?</summary><p>Yes. Rakes are unloaded at our private siding and moved straight into storage. See our <a class="text-link" href="/private-railway">private railway siding</a>.</p></details>
    <details><summary>Are you ISO certified?</summary><p>Yes: ISO 9001, ISO 14001 and ISO 45001.</p></details>
   </div>''',
   19:f'''
   <div class="mono-head first"><small>Integrated steel yard</small><h2>Rail to road in one yard</h2></div>
   <ol class="seq-rail">
    <li><span>01</span><strong>Private rail siding</strong><p>Direct rake handling with no third party in between.</p><a href="/private-railway">Siding {arrow_svg}</a></li>
    <li><span>02</span><strong>Overhead cranes</strong><p>EOT cranes (5–45 T) &amp; truck-mounted cranes (8–70 T).</p><a href="/material">Equipment {arrow_svg}</a></li>
    <li><span>03</span><strong>Weighing &amp; yard</strong><p>Six electronic weighbridges (60–100 MT) on site.</p><a href="/warehouse">Warehousing {arrow_svg}</a></li>
    <li><span>04</span><strong>Road delivery</strong><p>Onward dispatch to plants &amp; buyers by our fleet.</p><a href="/transportation">Fleet {arrow_svg}</a></li>
   </ol>
   <div class="mono-head"><small>Clients &amp; recognition</small><h2>Who we work for</h2></div>
   <div class="ed-list">
    <div class="ed-row"><span class="ed-idx">01</span><h3>SAIL &amp; Tata Steel</h3><p>35 lakh tonnes transported reliably across central and western India.</p></div>
    <div class="ed-row"><span class="ed-idx">02</span><h3>Tata Steel, Jindal &amp; Ispat</h3><p>77 lakh tonnes handled across long-standing consignment agency operations.</p></div>
    <div class="ed-row"><span class="ed-idx">03</span><h3>Tata Steel Stockyard</h3><p>Honoured by Tata Steel in 2016 and awarded Best Vendor Service Award for 2017–18.</p></div>
   </div>
   <div class="quote-band">
    <figure><blockquote>“a benchmark stockyard across all yards of Tata Steel”</blockquote><figcaption>Amritpal Singh · Tata Steel</figcaption></figure>
    <figure><blockquote>“a perfect place for a steel logistics park”</blockquote><figcaption>Anirban Basu · Jindal Steel &amp; Power</figcaption></figure>
   </div>
   <p class="prose-note"><strong>Safety &amp; certification:</strong> ISO 9001, ISO 14001 &amp; ISO 45001 · CII SCALE Award 2024 · Best Vendor Service Award, Tata Steel 2017–18. <a class="text-link" href="/awards">See awards &amp; certifications →</a></p>
   <div class="mono-head"><small>FAQ</small><h2>Steel stockyard questions</h2></div>
   <div class="hair-faq">
    <details open><summary>Do you deliver to customers from the yard?</summary><p>Yes, by road. See our <a class="text-link" href="/transportation">steel transportation and road transport</a> services.</p></details>
   </div>'''
  }
  inner_content=custom_pages[i] if i in custom_pages else rows(details[i])
  if i==4:inner_content+='<div class="mono-head"><small>Volume log</small><h2>Project history</h2></div><div class="ed-list">'+''.join(f'<div class="ed-row simple"><span class="ed-idx">{idx:02d}</span><p>{esc(record)}</p></div>' for idx,record in enumerate(data['track'],1))+'</div>'
  section=spine_page(spine_kpis.get(i,[('NH-53','Nagpur'),('ISO','9001 · 14001 · 45001')]),inner_content,has_videos=(i in films),has_gallery=(i in galleries))
  if i==4:section+=partners_html.replace('class="partners"','class="partners partners-inline"')+reviews_all
  section+=render_videos(i)
  section+=render_gallery(i)
  section+='<div class="sec-head sub"><div><h2>Explore more</h2></div></div>'+explore_cards(i)
 extra_bottom=(partners_html+reviews_home) if i==0 else ''
 cta=f'<aside class="cta-band"><div><small>Dispatch &amp; enquiries</small><h2>Plan your shipment</h2><p><a href="https://www.google.com/maps/search/?api=1&amp;query=Swetal+Logistic+Mahalgaon+Nagpur" target="_blank" rel="noopener noreferrer">16 Km Stone, NH-53, Bhandara Road, Nagpur</a> &nbsp;·&nbsp; <a href="tel:+919822202660">+91 98222 02660</a></p></div><a class="btn" href="/contacts">Talk to our team {arrow_svg}</a></aside>' if i!=17 else ''
 preload='<link rel="preload" as="image" href="/assets/mukund-group-logo.png" fetchpriority="high"><link rel="preload" as="image" href="/assets/road.webp" fetchpriority="high">' if i==0 else ''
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
