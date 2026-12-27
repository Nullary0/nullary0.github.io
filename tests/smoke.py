import os
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
url=(ROOT/'index.html').as_uri()
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,args=['--no-sandbox'])
 for width,height in [(1440,960),(768,1024),(390,844),(320,740)]:
  page=browser.new_page(viewport={'width':width,'height':height},reduced_motion='reduce')
  errors=[];external=[]
  page.on('pageerror',lambda e: errors.append(str(e)))
  page.on('request',lambda r: external.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto(url)
  assert page.title().startswith('Nullary')
  assert page.locator('article.project:visible').count()==5
  assert page.locator('#demo-status').inner_text()=='PASS'
  page.get_by_role('button',name='Add macOS',exact=True).focus();page.keyboard.press('Enter')
  assert page.locator('#demo-status').inner_text()=='FAIL'
  assert page.locator('#demo-count').inner_text()=='2/3 required jobs'
  assert page.locator('#mac-status').inner_text()=='cancelled'
  page.get_by_role('button',name='Linux + Windows',exact=True).click()
  assert page.locator('#demo-status').inner_text()=='PASS'
  for name,count in [('Git',2),('QA & reports',1),('CI & releases',2),('All',5)]:
   page.get_by_role('button',name=name,exact=True).click();assert page.locator('article.project:visible').count()==count
  page.locator('summary').click();assert page.locator('details').evaluate('(el)=>el.open')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'overflow {width}'
  assert not errors,errors
  assert not external,external
  page.close();print(f'PASS {width}x{height}: policy toggle, project filters, details, no overflow, no external traffic')
 no_js=browser.new_page(java_script_enabled=False);no_js.goto(url)
 assert no_js.locator('.project:visible').count()==5
 assert no_js.locator('.filters:visible').count()==0
 assert no_js.locator('a[href="https://nullary0.github.io/RenameRadar/"]').count()==1
 print('PASS no JavaScript: all projects and links remain accessible')
 browser.close()
