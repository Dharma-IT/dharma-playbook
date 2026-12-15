import re, pathlib, urllib.request, concurrent.futures
root=pathlib.Path('.')
s=root.joinpath('reference.html').read_text(encoding='utf-8')
s=re.sub(r'<script defer data-domain=.*?</script>', '', s)
s=s.replace('<script src="image-slot.js"></script>', '')
assets=set(re.findall(r'uploads/[^\s<>"\'\)]+|uploads/[^"\'<>]+?\.(?:gif|jpg|png|mp4)',s))
assets=set(re.findall(r'uploads/[^"\'<>]*?\.(?:gif|jpg|png|mp4)',s))
def get(p):
 if p.endswith('.mp4'): return
 try:
  dest=root/'public'/p; dest.parent.mkdir(parents=True,exist_ok=True)
  urllib.request.urlretrieve('https://playbook.trueseamoss.net/'+urllib.parse.quote(p),dest)
  return p
 except Exception as e: return str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
 results=list(pool.map(get,assets))
for p in assets:
 if p.endswith('.mp4'): s=s.replace(p,'https://playbook.trueseamoss.net/'+p)
root.joinpath('index.html').write_text(s,encoding='utf-8')
print('Assets:',len(assets),'Downloaded:',sum(bool(x) and not x.startswith('HTTP') for x in results))
print([x for x in results if x and x.startswith('HTTP')])
