import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM_PATH'],args=['--no-sandbox'])
 for w,h in [(320,568),(393,852),(844,390),(1280,900)]:
  ctx=b.new_context(viewport={'width':w,'height':h},has_touch=w<1000,is_mobile=w<1000)
  a=ctx.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
  a.goto('http://127.0.0.1:8765/?qa=1')
  for sel in ['#campaign','#start','#daily','#roles button']:
   for el in a.locator(sel).all():
    box=el.bounding_box();assert box['x']>=0 and box['x']+box['width']<=w+1 and box['y']>=-1 and box['y']+box['height']<=h+1 and box['height']>=44,(w,sel,box)
  a.screenshot(path=f'qa-v12-menu-{w}.png')
  for button in ['#start','#daily','#campaign']:
   a.locator(button).click()
   assert a.locator('#fortCount').inner_text()=='3/6 fortalezas'
   a.locator('#focus').click()
   a.evaluate('__qa.step(120)')
   if button=='#start':a.screenshot(path=f'qa-v12-battle-{w}.png')
   a.evaluate("""() => {const s=__qa.state();s.heroes.forEach(h=>{h.dead=999;h.think=999});s.sites.forEach((v,i)=>{v.team=i===0?1:0;v.shield=0;v.next=999;v.pressure=i===0?99.99:0});s.score=[0,200];s.units=[];s.wagons=[];s.nextWagon=999;const v=s.sites[0];s.units.push({id:'test',type:'unit',team:0,x:v.x,y:v.y,hp:100,max:100,atk:6,speed:28,cd:0,goal:v.id});__qa.step(1)}""")
   assert a.evaluate('__qa.phase()')=='end';assert a.evaluate('__qa.state().winner')==0
   assert "Conquista total" in a.locator('.result-reason').inner_text()
   assert a.locator('.result-score small').inner_text()=='Fortalezas';assert a.locator('.result-score span').all_text_contents()==['6','0']
   assert a.locator('#fortCount').inner_text()=='6/6 fortalezas'
   assert a.evaluate('__qa.state().left')>180
   save=a.evaluate("JSON.parse(localStorage.fv07)")
   a.evaluate('__qa.step(50)')
   assert a.evaluate("JSON.parse(localStorage.fv07)")==save
   if button=='#start':a.screenshot(path=f'qa-v12-result-{w}.png')
   a.locator('#back').click()
  assert a.evaluate('JSON.parse(localStorage.fv07).wins')==3
  assert a.evaluate('JSON.parse(localStorage.fv07).campaign.results.length')==1
  assert not errors,errors
  ctx.close();print('PASS conquest, 3 modes',w,h)
 b.close()
