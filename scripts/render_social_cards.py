#!/usr/bin/env python3
"""Convert current sitemap-mapped static SVG heroes to 1200x630 social PNG cards."""
import argparse, concurrent.futures, hashlib, io, json, re, subprocess
from pathlib import Path
from urllib.parse import urlsplit, unquote
from lxml import etree, html
from PIL import Image, ImageChops, ImageStat

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo',type=Path,required=True,help='Git repository containing the exact SVG and HTML content')
parser.add_argument('--ref',default='HEAD')
parser.add_argument('--out',type=Path,required=True,help='Output directory for PNGs (assets/social) and mapping')
parser.add_argument('--workers',type=int,default=4)
args=parser.parse_args()
base='https://dawidmillenium-design.github.io/globalcoworkingwithmatchamaya/'
repo=args.repo.resolve(); out=args.out.resolve(); target=out/'assets'/'social'; target.mkdir(parents=True,exist_ok=True)
def git(path):
 return subprocess.check_output(['git','-C',str(repo),'show',f'{args.ref}:{path}'])
def sha256(b): return hashlib.sha256(b).hexdigest()
sitemap=etree.fromstring(git('sitemap.xml'))
urls=sitemap.xpath('//*[local-name()="loc"]/text()')
mappings=[]
for url in urls:
 if not url.startswith(base): raise ValueError(url)
 page=unquote(url.removeprefix(base)) or 'index.html'
 doc=html.fromstring(git(page))
 svg_url=doc.xpath('//figure[contains(concat(" ",normalize-space(@class)," ")," phase18-hero ")]/img/@src')
 assert len(svg_url)==1 and svg_url[0].removeprefix(base).removeprefix('/globalcoworkingwithmatchamaya/').startswith('assets/heroes/') and svg_url[0].endswith('.svg'), (page,svg_url)
 svg_rel=unquote(svg_url[0].removeprefix(base).removeprefix('/globalcoworkingwithmatchamaya/'))
 svg_alt=doc.xpath('//meta[@property="og:image:alt"]/@content')
 png_rel='assets/social/'+Path(svg_rel).stem+'.png'
 assert any(svg_rel in x for x in doc.xpath('//img/@src')), (page, svg_rel)
 mappings.append(dict(page=page, canonical=url, svg=svg_rel, png=png_rel, png_url=base+png_rel, alt=svg_alt[0] if svg_alt else None))
assert len(urls)==len(set(urls))==len(mappings)
unique={m['svg']:m for m in reversed(mappings)}
assert len(unique)==len(set(m['png'] for m in mappings))
def render(m):
 svg=git(m['svg'])
 root=etree.fromstring(svg)
 assert root.get('width')=='1200' and root.get('height')=='600',m['svg']
 assert not root.xpath('//*[local-name()="script" or local-name()="image" or local-name()="foreignObject"]'),m['svg']
 result=subprocess.run(['inkscape','--pipe','--export-type=png','--export-filename=-'],input=svg,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 source=Image.open(io.BytesIO(result.stdout)).convert('RGBA')
 assert source.size==(1200,600)
 assert source.getextrema()[-1]==(255,255)
 rgb=source.convert('RGB')
 # Match edge pixels, with no crop, scaling, or text movement.
 fitted=Image.new('RGB',(1200,630))
 fitted.paste(rgb,(0,15))
 fitted.paste(rgb.crop((0,0,1200,1)).resize((1200,15)),(0,0))
 fitted.paste(rgb.crop((0,599,1200,600)).resize((1200,15)),(0,615))
 # Make palette PNG of anti-aliased vector illustration with objectively low error.
 png=fitted.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
 delta=ImageChops.difference(fitted,png.convert('RGB'))
 stat=ImageStat.Stat(delta)
 mae=sum(stat.mean)/3
 if mae>.8:
  png=fitted
  mae=0
 path=out/m['png']; png.save(path,format='PNG',optimize=True)
 with Image.open(path) as verify:
  assert verify.size==(1200,630) and verify.format=='PNG'
  verify.verify()
 raw=path.read_bytes()
 return dict(m, width=1200,height=630,bytes=len(raw),sha256=sha256(raw),svg_sha256=sha256(svg),mode=png.mode,mean_channel_error=round(mae,5))
with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
 results=list(pool.map(render,unique.values()))
assert len(results)==len(set(m['sha256'] for m in results))
assert len(list(target.glob('*.png')))==len(results)
commit=subprocess.check_output(['git','-C',str(repo),'rev-parse',args.ref],text=True).strip()
by_svg={m['svg']:m for m in results}
page_results=[dict(by_svg[m['svg']],**m) for m in mappings]
manifest=dict(source_commit=commit,source_count=len(results),page_count=len(page_results),width=1200,height=630,padding_px=15,total_bytes=sum(m['bytes'] for m in results),min_bytes=min(m['bytes'] for m in results),max_bytes=max(m['bytes'] for m in results),max_mean_channel_error=max(m['mean_channel_error'] for m in results),palette_images=sum(m['mode']=='P' for m in results),mapping=page_results)
(out/'social-card-manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in manifest.items() if k!='mapping'},indent=2))
