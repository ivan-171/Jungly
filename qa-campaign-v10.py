import os,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 for w,h in [(320,568),(393,852),(844,390),(1280,900)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=w<1000,is_mobile=w<1000)
  a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
  # Synthetic old-version data; actual user save is never accessed.
  a.add_init_script("if(localStorage.getItem('fv07')===null)localStorage.setItem('fv07',JSON.stringify({games:4,wins:2,best:51,xp:300,daily:{'2026-12-24':12}}))")
  a.goto('http://127.0.0.1:8765/?qa=1');assert a.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  a.locator('#campaign').click();assert a.evaluate('__qa.phase()')=='play'
  assert a.locator('#missionLive').is_visible();assert a.locator('#missionCount').inner_text()=='0/14'
  assert a.evaluate("JSON.parse(localStorage.fv07).campaign.results.length")==0
  a.locator('#pause').click();assert a.evaluate('__qa.paused()');a.locator('#resume').click()
  a.locator('#focus').click();a.evaluate('__qa.step(250)');assert a.locator('#missionCount').inner_text()!='0/14'
  a.locator('#heal').click();a.evaluate('__qa.step(3902)');assert a.evaluate('__qa.phase()')=='end'
  assert a.locator('.campaign-result').is_visible();d=a.evaluate("JSON.parse(localStorage.fv07)");assert d['games']==5 and d['campaign']['results'] and d['daily']['2026-12-24']==12
  if w==393:
   a.reload();assert '2/3' in a.locator('#campaign').inner_text()
   a.screenshot(path='qa-campaign-continuation.png')
   a.locator('#campaign').click();a.evaluate('__qa.step(3902)')
   assert a.evaluate("JSON.parse(localStorage.fv07).campaign.results.length")==2
   a.locator('#again').click();a.evaluate('__qa.step(3902)')
   d=a.evaluate("JSON.parse(localStorage.fv07)");assert d['campaigns']==1 and len(d['campaign']['results'])==3 and d['games']==7
   a.locator('#back').click();assert 'iniciar campaña' in a.locator('#campaign').inner_text().lower()
   a.locator('#daily').click();a.evaluate('__qa.step(3902)')
   d=a.evaluate("JSON.parse(localStorage.fv07)");assert d['games']==8 and d['campaigns']==1
  assert not errors,errors
  c.close();print('PASS',w,h)
 b.close()
