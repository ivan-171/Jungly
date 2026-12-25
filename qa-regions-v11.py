import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 for w,h in [(320,568),(393,852),(844,390),(1280,900)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=w<1000,is_mobile=w<1000)
  a=c.new_page();errors=[];a.on('pageerror',lambda e:errors.append(str(e)));a.goto('http://127.0.0.1:8765/?qa=1');a.evaluate('document.fonts.ready')
  if w in [844,1280]:a.screenshot(path=f'qa-intro-{w}.png')
  for selector in ['#campaign','#start','#daily','#roles button']:
   for el in a.locator(selector).all():
    box=el.bounding_box();assert box['x']>=0 and box['x']+box['width']<=w+1 and box['height']>=44 and box['y']>=-1 and box['y']+box['height']<=h+1,(w,selector,box)
  a.locator('#campaign').click()
  names=['Bosque del Vado','La Marca Otoñal','Paso de la Escarcha']; hashes=[]
  for i,name in enumerate(names):
   assert a.evaluate('__qa.region()')==i
   assert a.locator('#battleRegion').inner_text()==name
   a.locator('#focus').click();a.evaluate('__qa.step(250)')
   hashes.append(a.evaluate("document.querySelector('canvas').toDataURL().slice(-1200)"))
   if w==393:a.screenshot(path=f'qa-region-{i}.png')
   a.evaluate('__qa.step(3902)')
   if i<2:a.locator('#again').click()
  assert len(set(hashes))==3
  assert a.evaluate("JSON.parse(localStorage.fv07).campaign.results.length")==3
  assert not errors,errors
  c.close();print('PASS regions',w,h)
 b.close()
