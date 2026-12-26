"""Render the static site from shared templates and the verified project catalogue."""
from pathlib import Path
import json,html
ROOT=Path(__file__).resolve().parent.parent
DATA=json.loads((ROOT/'assets/work/projects.json').read_text())
P={p['id']:p for p in DATA}
PHOTO_COUNT=len(DATA)
VER='20261226-painting'
ARROW='<svg class="arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19 19 5M5 5h14v14"/></svg>'
SERVICES=[
 {'slug':'interior-painting','name':'Interior painting','short':'Interiors','category':'painting','image':3,'heading':'Colour that feels<br>like home.','description':'We help you choose colours in the light of your room, cover floors and furniture, then prepare and paint the walls. Choose a single accent wall or repaint the whole home.','points':['Room and full-home painting','Colour and finish selection','Surface preparation and repainting'],'lead':'Fresh colour. A more personal space.','enquiry':'Interior painting'},
 {'slug':'exterior-painting','name':'Exterior painting','short':'Exteriors','category':'exteriors','image':49,'heading':'A better first<br>impression.','description':'Choose shades for the walls, balconies and window frames. We clean the surface, fill minor cracks and apply primer and weather-resistant paint.','points':['Residential exterior painting','Surface assessment and preparation','Facade colour combinations'],'lead':'Thoughtful finishes, from the outside in.','enquiry':'Exterior painting'},
 {'slug':'wall-textures','name':'Decorative textures','short':'Textures','category':'textures','image':18,'heading':'More depth.<br>More character.','description':'Marble-inspired veining, architectural stone effects, ornamental patterns and softly textured surfaces. Find a direction in our work and talk to us about bringing it to your space.','points':['Marble and stone-inspired effects','Ornamental and metallic finishes','Feature walls and subtle textures'],'lead':'A surface worth a closer look.','enquiry':'Decorative textures'},
 {'slug':'wall-art','name':'Wall art & murals','short':'Wall art','category':'artwork','image':12,'heading':'Your wall.<br>A work of art.','description':'Explore devotional scenes, tree-inspired compositions and sculptural wall features. Share a reference or an idea and discuss the style, scale and surface with our team.','points':['Decorative and devotional artwork','Tree and nature-inspired compositions','Dimensional wall features'],'lead':'A personal statement, made part of the room.','enquiry':'Wall artwork'},
 {'slug':'wood-finishes','name':'Wood finishes','short':'Wood finishes','category':'wood','image':64,'heading':'Details that bring<br>a space together.','description':'Explore finishing options for doors, frames and wooden features. Share the existing surface and the appearance you have in mind so we can discuss a suitable approach.','points':['Doors, frames and wooden features','Finish and colour consultation','Refinishing options'],'lead':'A considered finish for your wooden features.','enquiry':'Wood finishes'},
 {'slug':'wallpaper','name':'Wallpaper','short':'Wallpaper','category':'wallpaper','image':52,'heading':'A fresh layer<br>of personality.','description':'Discuss wall coverings for a feature wall or a complete room. Bring a pattern you love, your wall measurements and photographs of the space to start the conversation.','points':['Feature walls and room schemes','Pattern and colour selection','Wall preparation and installation'],'lead':'Pattern and colour, chosen around your room.','enquiry':'Wallpaper'}
]
S={s['slug']:s for s in SERVICES}
STYLES={'marble':'Marble effects','stone':'Stone & concrete','pattern':'Patterned finishes','subtle':'Subtle textures','metallic':'Gold details','special':'Sculptural textures'}
ORDER=[27,49,28,52,39,29,38,46,55,30,31,40,41,48,59,32,34,35,60,36,37,44,50,33,18,12,51,42,17,3,61,25,21,24,53,20,23,26,54,6,47,2,56,7,8,11,57,1,45,14,58,15,16,19,62,22,5,9,63,43]
# Keep wood photos in source order within the mixed portfolio.
for offset, project in enumerate(p for p in DATA if p['service']=='wood-finishes'):
 ORDER.insert(4 + offset * 6, project['id'])
if len(ORDER) != len(DATA) or set(ORDER) != set(P):
 raise ValueError('The portfolio must include every project exactly once')
from urllib.parse import quote

def e(value):return html.escape(str(value),quote=True)
def whatsapp(service=''):
 text='Hello Painters & Textures, I would like to discuss '+(service.lower() if service else 'a painting project')+'.'
 return 'https://wa.me/917026193396?text='+quote(text)
def contact(service='',label='Chat on WhatsApp'):
 return f'<a class="button" href="{whatsapp(service)}" target="_blank" rel="noopener">{label} <span aria-hidden="true"></span></a>'
def image(i,eager=False):
 p=P[i]
 return f'<img src="{p["src"] if eager else p["thumbnail"]}" alt="{e(p["description"] if p["service"] in ("exterior-painting","wallpaper","wood-finishes") else p["title"])}" width="{p["width"]}" height="{p["height"]}" loading="{"eager" if eager else "lazy"}" decoding="async" {"fetchpriority=high" if eager else ""}>'
def card(i):
 p=P[i]
 layout = ' data-layout="wide"' if p['service'] in ('wallpaper','wood-finishes') and p['width']>p['height'] else ''
 return f'<button class="photo"{layout} data-project="{i}" data-service="{p["service"]}" data-full="{p["src"]}" data-title="{e(p["title"])}" data-reference="{p["reference"]}" aria-label="View {e(p["title"])}">{image(i)}<span>{e(p["title"])}</span></button>'
def gallery(ids,filters=False,limit=12):
 buttons='<div class="filters" role="group" aria-label="Filter photos"><button data-filter="all" aria-pressed="true">All</button>'+''.join(f'<button data-filter="{s["slug"]}" aria-pressed="false">{s["short"]}</button>' for s in SERVICES if s['category'])+'</div>' if filters else ''
 variant = ' wallpaper-gallery' if not filters and ids and all(P[i]['service']=='wallpaper' for i in ids) else ''
 if not filters and ids and all(P[i]['service']=='wood-finishes' for i in ids):
  variant = ' wood-gallery'
 return buttons+f'<div class="photos{variant}" data-limit="{limit}">'+''.join(card(i) for i in ids)+'</div>'+('<button class="button secondary load-more" id="load-more">Show more photos</button>' if len(ids)>limit else '')
def rate_line(service):
 if 'rate' not in service:
  return ''
 return f'<span class="rate-line">Est. {e(service["rate"])} per sq ft</span>'

def service_cards():
 return '<div class="services-grid">'+''.join(f'<a class="service-card" href="/services/{s["slug"]}/"><h3>{s["name"]}<span aria-hidden="true"></span></h3><p>{e(s["summary"])}</p>{rate_line(s)}</a>' for s in SERVICES)+'</div>'
summaries={
 'interior-painting':'Wall preparation and fresh colour for rooms or full homes.',
 'exterior-painting':'Weather-resistant paint for facades, balconies and trims.',
 'wall-textures':'Marble effects, subtle textures and decorative patterns.',
 'wall-art':'Murals, stencils and sculptural wall features.',
 'wood-finishes':'Finishing options for doors, frames and wooden details.',
 'wallpaper':'Patterns and wall coverings to suit your room.'}
for s in SERVICES:s['summary']=summaries[s['slug']]
S['interior-painting'].update(rate='₹14–₹26', factors='wall condition, paint and finish')
S['exterior-painting'].update(rate='₹16–₹26', factors='repairs, paint and building access')

STAGES = [
 ('before', 'Pre-painting', [
  ('site-visit', 'Site visit & scheduling', 'Call or message us to choose a convenient time for a site visit.'),
  ('measurement', 'Site measurement', 'We measure the walls and subtract doors and windows to calculate the area to paint.'),
  ('shades', 'Colour consultation', 'Compare shades in the light of your space and choose a finish for each wall.'),
  ('quote', 'Quotation & schedule', 'Review the paint, preparation costs and proposed dates before work begins.'),
 ]),
 ('during', 'Work in progress', [
  ('masking', 'Masking & covering', 'We cover floors and furniture and tape off switches, frames and edges.'),
  ('preparation', 'Surface preparation', 'We scrape off loose paint, fill small cracks and sand rough patches smooth.'),
  ('painting', 'Painting', 'We prime where needed and let each coat dry before applying the next.'),
  ('inspection', 'Expert inspection', 'We check edges, corners and colour coverage in good light and mark any spots that need a touch-up.'),
 ]),
 ('after', 'Post-painting', [
  ('walkthrough', 'Customer walkthrough', 'Walk through the finished space with us and point out any spots that need attention.'),
  ('handover', 'Site handover', 'We finish touch-ups, remove the masking and clean the work area before handing it back.'),
  ('completion', 'Project completed', 'We explain when you can move furniture back and how to care for the new paint.'),
 ]),
]

def painting_process():
 tabs, panels = [], []
 for key, stage, steps in STAGES:
  tabs.append(f'<button type="button" id="tab-{key}" aria-controls="stage-{key}">{stage}</button>')
  items = ''.join(
   f'<li><img src="/assets/process/{name}.webp" width="378" height="333" alt="" loading="lazy" decoding="async">'
   f'<span class="step-number">Step {i:02}</span><h3>{e(title)}</h3><p>{e(detail)}</p></li>'
   for i, (name, title, detail) in enumerate(steps, 1)
  )
  panels.append(f'<div class="stage" id="stage-{key}"><h3 class="stage-name">{stage}</h3>'
                f'<ol class="steps" role="list">{items}</ol></div>')
 return (
  '<section id="process" class="section wrap" aria-labelledby="process-title">'
  '<div class="section-heading"><h2 id="process-title">Our painting process</h2>'
  '<a class="text-link" href="' + whatsapp('a painting site visit') + '" target="_blank" rel="noopener">Request a site visit →</a></div>'
  '<div class="stage-tabs" hidden>' + ''.join(tabs) + '</div>' + ''.join(panels) + '</section>'
 )

def painting_intro(service):
 return (
  '<div class="painting-intro"><div>'
  f'<h1>{service["name"]}</h1><p>{e(service["description"])}</p>'
  '<a class="text-link" href="/#process">See our painting process →</a></div>'
  '<aside class="estimate" aria-label="Estimated painting cost">'
  f'<h2><span>Estimated price</span>{service["rate"]} <small>per sq ft</small></h2>'
  '<p>This estimate covers primer and two coats of paint on the measured wall area. '
  f'We confirm the price after a site visit, based on {service["factors"]}.</p>'
  + contact(service['enquiry'] + ' and a site visit', 'Get a quote on WhatsApp') + '</aside></div>'
 )

def viewer():return '<dialog id="lightbox" aria-labelledby="photo-title"><div class="viewer-top"><span id="photo-counter" aria-live="polite"></span><button id="close-photo" aria-label="Close photo">×</button></div><div class="viewer-stage"><button id="previous-photo" aria-label="Previous photo">←</button><img id="lightbox-image" alt=""><button id="next-photo" aria-label="Next photo">→</button></div><div class="viewer-bottom"><h2 id="photo-title"></h2><a id="ask-photo" class="button" href="https://wa.me/917026193396" target="_blank" rel="noopener">Ask about this finish </a></div></dialog>'
def page(title,description,body,path='/',share_image=27):
 extra_css = '<link rel="stylesheet" href="/assets/wallpaper.css">' if path in ('/services/wallpaper/', '/projects/') else ''
 if path in ('/services/wood-finishes/', '/projects/'):
  extra_css += '<link rel="stylesheet" href="/assets/wood.css">'
 header=(ROOT/'templates/header.html').read_text();footer=(ROOT/'templates/footer.html').read_text()
 schema={'@context':'https://schema.org','@type':'HousePainter','name':'Painters & Textures','url':'https://paintersandtextures.com','telephone':'+917026193396','email':'paintersandtextures@gmail.com','address':{'@type':'PostalAddress','streetAddress':'84/2, 4th Cross, LG Ramanna Layout, Rajarajeshwari Nagar, Laggere','addressLocality':'Bengaluru','addressRegion':'Karnataka','addressCountry':'IN'}}
 return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#142b3f"><title>{e(title)} | Painters & Textures</title><meta name="description" content="{e(description)}"><link rel="canonical" href="https://paintersandtextures.com{path}"><meta property="og:title" content="{e(title)} | Painters & Textures"><meta property="og:description" content="{e(description)}"><meta property="og:image" content="https://paintersandtextures.com{P[share_image]["src"]}"><link rel="icon" href="/assets/pt-logo.png"><link rel="stylesheet" href="/assets/simple.css?v={VER}">{extra_css}<script src="/assets/simple.js?v={VER}" defer></script><script type="application/ld+json">{json.dumps(schema)}</script></head><body id="top">'+header+'<main id="main">'+body+'</main>'+footer+viewer()+'</body></html>'
def write(path,text):
 p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)
home='<section class="hero wrap"><div><p class="eyebrow">PAINTERS & TEXTURES · BENGALURU</p><h1>Beautiful walls.<br>Made for your space.</h1><p>Interior and exterior painting, decorative textures and wall art.</p>'+contact()+'</div><div class="hero-photo">'+image(27,True)+'</div></section>'
home+='<section class="section wrap" id="services"><div class="section-heading"><h2>Our services</h2></div>'+service_cards()+'</section>'
home+=painting_process()
home+='<section class="section work-section" id="work"><div class="wrap"><div class="section-heading"><h2>Our work</h2><a class="text-link" href="/projects/">View all photos →</a></div>'+gallery([27,28,12,49,3,29],limit=6)+'</div></section>'
write('index.html',page('Painting & Wall Textures in Bengaluru','Painting, decorative textures and wall art in Bengaluru. View our work and contact Painters & Textures.',home))
write('services/index.html',page('Our Services','Explore painting, wall textures, wall art, wood finishes and wallpaper.', '<section class="section wrap page-intro"><h1>Our services</h1><p>Find the right finish for your space.</p>'+service_cards()+'</section>','/services/'))
for s in SERVICES:
 ids=[i for i in ORDER if P[i]['service']==s['slug']]
 body='<section class="section wrap page-intro"><a class="back" href="/services/">← All services</a>'
 if 'rate' in s:
  body+=painting_intro(s)
  body+=f'<h2 class="examples">{s["name"].split()[0]} projects</h2>'
 else:
  body+=f'<h1>{s["name"]}</h1><p>{s["summary"]}</p>'
 if ids:body+=gallery(ids,limit=len(ids) if s['slug'] in ('wallpaper','wood-finishes') else 12)
 if not ids or s['slug'] in ('wallpaper','wood-finishes'):body+='<div class="consultation"><h2>Tell us what you have in mind.</h2><p>Share a photo of your space to discuss colours, materials and a quotation.</p>'+contact(s['enquiry'])+'</div>'
 body+='</section>'
 write('services/'+s['slug']+'/index.html',page(s['name']+' in Bengaluru',s['summary'],body,'/services/'+s['slug']+'/',s['image'] if 'rate' in s or s['slug'] in ('wallpaper','wood-finishes') else 27))
write('projects/index.html',page('Our Work','View our painting, decorative textures and wall-art projects.', '<section class="section wrap page-intro"><h1>Our work</h1><p>Choose a service or open a photo for a closer look.</p>'+gallery(ORDER,True)+'</section>','/projects/'))
write('404.html',page('Page not found','Explore our services and work.','<section class="section wrap page-intro"><h1>Page not found</h1><p><a class="text-link" href="/">Back to home →</a></p></section>'))
urls=['/','/services/','/projects/']+[f'/services/{s["slug"]}/' for s in SERVICES]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://paintersandtextures.com{p}</loc></url>' for p in urls)+'</urlset>')
write('data/services.json',json.dumps(SERVICES,indent=2)+'\n')
print('Rendered site with', len(DATA), 'project photos.')
