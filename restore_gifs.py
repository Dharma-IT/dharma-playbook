from pathlib import Path
from bs4 import BeautifulSoup
s=BeautifulSoup(Path('index.html').read_text(encoding='utf-8'),'html.parser')
r=BeautifulSoup(Path('reference.html').read_text(encoding='utf-8'),'html.parser')
for current,original in zip(s.select('.check-card'),r.select('.product-pane')[0].select('.check-card')):
 media=original.find('img').parent
 current.append(BeautifulSoup(str(media),'html.parser'))
for current,original in zip(s.select('.benefit'),r.select('.product-pane')[0].select('.benefit')):
 img=original.find('img',src=lambda x:x and x.startswith('uploads/'))
 if img: current.append(BeautifulSoup(str(img.parent),'html.parser'))
Path('index.html').write_text(str(s),encoding='utf-8')
print('Restored GIFs:',len(s.select('img[src$=".gif"]')))
