#!/usr/bin/env python3
"""Package reviewed generation masters and apply the requested artwork replacement."""
from pathlib import Path
from PIL import Image, ImageOps
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[2]
assets=[]
specs=[
    ('bride','photo1.jpg','Sneha','AI-generated painted portrait of Sneha in a burgundy sari with gold earrings','50% 35%',[[.20,.16,.76,.58]]),
    ('groom','photo2.jpg','Sanghpal','AI-generated painted portrait of Sanghpal in an ivory shirt','50% 32%',[[.25,.13,.77,.58]]),
    ('garden','photo3.jpg','Garden portrait','AI-generated watercolor of Sneha and Sanghpal together in an imagined botanical garden','50% 50%',[[.23,.18,.45,.55],[.42,.06,.63,.44]]),
    ('walk','photo4.jpg','The garden walk','AI-generated full-length painting of Sneha and Sanghpal on an imagined garden path','50% 50%',[[.28,.10,.46,.27],[.47,.055,.64,.23]]),
    ('together','photo5.jpg','Together','AI-generated painted portrait of Sneha and Sanghpal smiling together','50% 35%',[[.13,.25,.45,.53],[.44,.175,.755,.45]]),
]
for key,filename,title,alt,position,heads in specs:
    source=ROOT/'work/generated'/f'{key}.png'
    image=ImageOps.exif_transpose(Image.open(source)).convert('RGB')
    image.thumbnail((1200,1200),Image.Resampling.LANCZOS)
    destination=ROOT/'public'/filename
    quality=82
    while True:
        image.save(destination,'JPEG',quality=quality,optimize=True,progressive=True)
        if destination.stat().st_size<=250_000 or quality<=70:break
        quality-=4
    with Image.open(destination) as check:
        assert max(check.size)<=1200 and not check.getexif() and not check.info.get('icc_profile')
    assets.append({'kind':'photo','source':filename,'title':title,'alt':alt,'width':image.width,'height':image.height,'objectPosition':position,'headBoxes':heads,'bytes':destination.stat().st_size,'quality':quality,'sha256':hashlib.sha256(destination.read_bytes()).hexdigest()})

# The garden landscape has both full heads inside this top-aligned preview crop.
og=Image.open(ROOT/'public/photo3.jpg').convert('RGB').crop((0,0,1200,630))
og.save(ROOT/'public/og.jpg','JPEG',quality=82,optimize=True,progressive=True)
assert (ROOT/'public/og.jpg').stat().st_size<300_000
(ROOT/'work/ARTWORK_ASSETS.json').write_text(json.dumps(assets,indent=2)+'\n')

details_path=ROOT/'DETAILS.md'
details=details_path.read_text().replace('Illustrations shown in place of photos.','AI-generated artwork based on supplied photos.')
details=details.replace('No real couple photos supplied. The previously approved original inline SVG illustrations remain temporarily; replace them after photos are provided.', '''Five couple photographs supplied on 28 November 2026 and archived unchanged in originals/. The user requested AI-generated artwork based on these references, styled for the website. Generated portraits replace the temporary fictional SVG characters; they are labeled as AI-generated artwork rather than real event photographs.

| Asset | Subject | Placement |
|---|---|---|
| photo1.jpg | Sneha portrait | Bride card and album |
| photo2.jpg | Sanghpal portrait | Groom card and album |
| photo3.jpg | Couple garden portrait | Album and OG artwork source |
| photo4.jpg | Full-length couple garden artwork | Album |
| photo5.jpg | Couple portrait | Album and footer |

Album order: photo3.jpg, photo4.jpg, photo5.jpg, photo1.jpg, photo2.jpg. The garden settings are artistic backgrounds, not confirmed venues or actual-event photographs.''')
details=details.replace('No real couple photos have been supplied. Previously approved original illustrations remain temporarily.','Five real source photographs are archived unchanged; the user requested generated portraits and couple artwork. No skin-tone filter or face reshaping is applied after generation.')
details_path.write_text(details)

page=ROOT/'public/index.html'
html=page.read_text()
start=html.index('# Wedding invitation details');end=html.index('\n-->',start)
html=html[:start]+details+html[end:]
for symbol,index in [('bride',0),('groom',1)]:
    asset=assets[index]
    pattern=r'<svg class="portrait-art"[^>]*>[\s\S]*?</svg>'
    replacement=f'<img class="portrait-art" src="{asset["source"]}" alt="{asset["alt"]}" width="{asset["width"]}" height="{asset["height"]}" loading="lazy" decoding="async" style="object-position:{asset["objectPosition"]}">'
    html=re.sub(pattern,replacement,html,count=1)
footer=assets[4]
html=html.replace('<svg class="footer-couple reveal" viewBox="0 0 250 280" role="img" aria-label="The same fictional illustrated bride and groom standing together"><use href="#couple-full"/></svg>',f'<div class="footer-couple reveal"><img src="photo5.jpg" alt="{footer["alt"]}" width="{footer["width"]}" height="{footer["height"]}" loading="lazy" decoding="async"></div>')
html=html.replace('Illustrations shown in place of photos.','AI-generated artwork based on supplied photos.').replace('Illustrated portraits','AI portraits based on photographs').replace('The illustrated album','The portrait collection').replace('Original illustrations · Tap a frame to explore','AI-generated artwork · Tap a frame to explore')

order=[assets[i] for i in [2,3,4,0,1]]
gallery=[{key:a[key] for key in ['kind','source','title','alt','width','height','objectPosition']} for a in order]
start=html.index('    // Replace illustration entries');end=html.index('\n  };',start)
html=html[:start]+'    // Reviewed AI-generated artworks from the supplied couple photographs.\n    gallery:'+json.dumps(gallery,ensure_ascii=False,indent=6)+html[end:]
html=html.replace("img.style.objectPosition=item.objectPosition;return img;", "img.style.objectPosition=item.objectPosition;if(!lightbox){img.style.height='auto';img.style.aspectRatio=item.width+'/'+item.height;}return img;")
html=html.replace("'Open '+item.title.toLowerCase()+' illustration'", "'Open '+item.title.toLowerCase()+' artwork'")

# Remove only the unused temporary fictional people/scenes, preserving all decorative symbols.
for symbol in ['bride-head','groom-head','portrait-bride','portrait-groom','couple-full','moment-garden','moment-celebration','moment-palace']:
    html=re.sub(r'\s*<symbol id="'+symbol+r'"[\s\S]*?</symbol>','',html,count=1)
css='''    /* ===== REVIEWED COUPLE ARTWORK ===== */
    img.portrait-art{display:block;object-fit:cover}
    .footer-couple{width:216px;height:230px;border:1px solid var(--gold);border-radius:48% 48% 0 0;overflow:hidden;background:var(--paper)}
    .footer-couple img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 30%}
    .album-item{min-width:0}.album-grid .album-art{display:block}
    @media(min-width:600px){#album-grid{grid-template-columns:repeat(2,minmax(0,1fr));max-width:840px;gap:34px}#album-grid .album-item:first-child{grid-column:1 / -1;width:100%;justify-self:center}#album-grid .album-item:nth-child(2){padding-top:0}#album-grid .album-item:first-child .album-frame,#album-grid .album-item:first-child .album-art{border-radius:42% 42% 0 0 / 28% 28% 0 0}}
'''
html=html.replace('    /* ===== REVIEWED COUPLE ARTWORK ===== */\n','') if '    /* ===== REVIEWED COUPLE ARTWORK ===== */\n' in html else html
html=html.replace('    /* ===== CELEBRATIONS ===== */',css+'    /* ===== CELEBRATIONS ===== */',1)
page.write_text(html)

archive=ROOT/'work/CONFIRMED_DETAILS.json';data=json.loads(archive.read_text())
data['values']['Demo notice']='AI-generated artwork based on supplied photos.'
data['flags']=[flag.replace('No real couple photos have been supplied. Previously approved original illustrations remain temporarily.','Five source photographs supplied; the user requested generated couple artwork, labeled as AI-generated.') for flag in data['flags']]
archive.write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps([{'file':a['source'],'dimensions':[a['width'],a['height']],'bytes':a['bytes']} for a in assets],indent=2))
print('OG bytes:',(ROOT/'public/og.jpg').stat().st_size)
print('Public bytes:',sum(p.stat().st_size for p in (ROOT/'public').iterdir()))
