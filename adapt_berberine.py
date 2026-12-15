from bs4 import BeautifulSoup
from pathlib import Path
s=BeautifulSoup(Path('index.html').read_text(encoding='utf-8'),'html.parser')
for e in s.select('[data-product], [data-product-btn]'):
 if e.get('data-product',e.get('data-product-btn')) != 'seamoss': e.decompose()
s.select_one('.prod-opt').clear()
s.select_one('.prod-opt').append('Berberine Plus')
s.title.string='Dharma Berberine Plus | Creator Playbook'
s.select_one('.badge').string='CREATOR GUIDE · DHARMA BERBERINE PLUS'
s.select_one('h1').string='How To Make a Video that Sells Berberine Plus'
for e in s.select('.marquee-group'):
 e.clear()
 for t in ['Dharma Berberine Plus','Metabolic Support','Glucose Balance Support','60 Capsules','30-Day Supply']:
  a=s.new_tag('span'); a.string=t; e.append(a); e.append(s.new_tag('span',attrs={'class':'dot'}))
for c,title,desc in zip(s.select('.check-card'),['1. Bottle & Label Shot','2. Daily Routine Shot','3. Capsules & Water Shot','4. Lifestyle Shot'],['Show the Dharma Berberine Plus bottle with the label facing the camera.','Show how the bottle fits into your real daily routine.','Film capsules beside a glass of water. Follow the current product label.','Capture a balanced meal, a walk, or your everyday wellness routine.']):
 c.select_one('h3').string=title
 for img in c.select('img'): img.decompose()
 p=s.new_tag('p'); p.string=desc; c.append(p)
steps=s.select('.timeline')[0].select('.tl-step')
for step,title,desc,note in [(steps[1],'The Routine (Keep It Real)','Explain how Berberine Plus fits into your day.','Never invent a repeat purchase or personal result.'),(steps[2],'The Product Moment','Show the bottle, capsules, and water.','Dharma lists two capsules daily with water, preferably before the main meal. Follow the current label.')]:
 step.select_one('h4').string=title; step.select_one('p').string=desc; step.select_one('.tl-note').string=note
b=s.select_one('.benefits'); b.clear()
for title,desc in [('Metabolic Support','Supports a healthy metabolism. Show balanced daily habits alongside the product.'),('Glucose Balance Support','Supports glucose balance. Do not imply treatment for diabetes or invent glucose readings.'),('Daily Energy','Supports everyday energy. Only describe changes you personally experienced.'),('Simple Daily Habit','60 capsules per bottle: a 30-day supply at the listed two-capsule daily serving.')]:
 e=s.new_tag('div',attrs={'class':'benefit'}); h=s.new_tag('h5'); h.string=title; p=s.new_tag('p'); p.string=desc; e.extend([h,p]); b.append(e)
s.select_one('.reminder').string='Choose one support message and keep it honest. Results vary; never promise weight loss or a specific timeline.'
hooks=['Two capsules, one simple addition to my routine.','Here is where Dharma Berberine Plus fits into my day.','What I check before adding a supplement.','A closer look at my Berberine Plus bottle.','Wellness habits I can keep consistent.','Let us read the Dharma label together.','My routine starts with keeping things simple.','Balanced meals, movement, and my daily routine.','Curious about Berberine Plus? Start with the label.','Here is how I organize my supplements.']
for e,t in zip(s.select('.hook .ex'),hooks): e.string=t
u=s.select_one('.say .comp-list'); u.clear()
for t in ['Supports a healthy metabolism*','Supports glucose balance*','Supports daily energy*','60 capsules · 30-day supply','An easy addition to my daily routine']:
 e=s.new_tag('li'); e.string=t; u.append(e)
for t in ['Natural Ozempic / Replaces GLP-1 medication','Treats diabetes / Guaranteed weight loss']:
 e=s.new_tag('li'); e.string=t; s.select_one('.never .comp-list').append(e)
for e in s.select('h4'):
 if e.text=='Prep the Jar':
  e.string='Prep the Bottle'; e.parent.parent.select_one('p').string='Use a clean Dharma Berberine Plus bottle. Keep the label legible and follow packaging storage instructions.'
for e in s.select('footer div'): e.string='Dharma Nutrition Clinic · Berberine Plus Creator Guide'
p=s.new_tag('p'); p.string='Reference videos below show another brand. Use for pacing, framing, and editing inspiration only; these are not Berberine Plus testimonials.'; s.select_one('#vidlibContent .hooks-inner').insert_before(p)
p=s.new_tag('p'); p.append(BeautifulSoup('Product reference: <a href="https://dharmanutritionclinic.com/products/berberine">Dharma Berberine Plus</a>. *Statements have not been evaluated by the FDA. This product is not intended to diagnose, treat, cure, or prevent any disease.','html.parser')); s.select_one('footer').insert_before(p)
for e in s.select('meta[property="og:image"],meta[property="og:url"],link[rel="icon"]'): e.decompose()
for e in s.select('meta[property="og:title"]'): e['content']=s.title.text
Path('index.html').write_text(str(s),encoding='utf-8')
print('Tabs:',len(s.select('[data-product-btn]')),'Panes:',len(s.select('.product-pane')))
