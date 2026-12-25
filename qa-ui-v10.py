import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 for w,h in [(320,568),(393,852),(844,390),(1280,900)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=w<1000,is_mobile=w<1000)
  a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
  a.goto('http://127.0.0.1:8765/?qa=1');a.evaluate('document.fonts.ready')
  for name in ['#campaign','#start','#daily','#roles']:
   el=a.locator(name);el.scroll_into_view_if_needed();box=el.bounding_box();assert box['x']>=-1 and box['x']+box['width']<=w+1,(w,name,box)
  assert a.evaluate("document.fonts.check('16px Frontier') && document.fonts.check('700 16px Score')")
  if w==320:a.screenshot(path='qa-jungly-320.png')
  a.locator('#roles button').nth(1).click();a.locator('#start').click();assert a.locator('#missionName').inner_text()=='Unidades'
  a.locator('#pause').click();a.locator('#resume').click()
  a.locator('#focus').click();a.evaluate('__qa.step(250)');a.locator('#heal').click()
  if w==393:a.screenshot(path='qa-jungly-game.png')
  a.evaluate('__qa.step(3902)');assert a.evaluate('__qa.phase()')=='end'
  assert a.evaluate("JSON.parse(localStorage.fv07).games")==1
  assert not errors,errors
  c.close();print('PASS',w,h)
 b.close()
