#!/usr/bin/env python3
"""Re-encode the selected artwork at full dimensions for mobile delivery."""
from pathlib import Path
from PIL import Image, ImageOps
import hashlib
import json

root=Path(__file__).resolve().parents[2]
manifest=json.loads((root/'work/ARTWORK_ASSETS.json').read_text())
sources=['bride','groom','garden','walk','together']
records=[]
for asset,key in zip(manifest,sources):
    destination=root/'public'/asset['source']
    before=destination.stat().st_size
    image=ImageOps.exif_transpose(Image.open(root/'work/generated'/f'{key}.png')).convert('RGB')
    image.thumbnail((1200,1200),Image.Resampling.LANCZOS)
    image.save(destination,'JPEG',quality=76,optimize=True,progressive=True)
    with Image.open(destination) as check:
        assert not check.getexif() and not check.info.get('icc_profile') and max(check.size)<=1200
    after=destination.stat().st_size
    asset.update(bytes=after,quality=76,sha256=hashlib.sha256(destination.read_bytes()).hexdigest())
    records.append({'file':asset['source'],'before':before,'after':after,'saved':before-after,'dimensions':[image.width,image.height]})
og=root/'public/og.jpg';before=og.stat().st_size
image=Image.open(root/'public/photo3.jpg').convert('RGB').crop((0,0,1200,630))
image.save(og,'JPEG',quality=76,optimize=True,progressive=True)
records.append({'file':'og.jpg','before':before,'after':og.stat().st_size,'saved':before-og.stat().st_size,'dimensions':[1200,630]})
(root/'work/ARTWORK_ASSETS.json').write_text(json.dumps(manifest,indent=2)+'\n')
result={'files':records,'before':sum(r['before'] for r in records),'after':sum(r['after'] for r in records)}
result['savedPercent']=round((1-result['after']/result['before'])*100,1)
(root/'work/PRODUCTION_ASSET_RESULTS.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
