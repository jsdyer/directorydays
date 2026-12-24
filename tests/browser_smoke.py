from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os,threading
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
class Quiet(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw):super().__init__(*a,directory='dist',**kw)
    def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
threading.Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:%s/'%server.server_port
Path('browser-checks').mkdir(exist_ok=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    for width in [1280,390,320]:
        p=browser.new_page(viewport={'width':width,'height':900},accept_downloads=True,locale='en-CA')
        p.set_default_timeout(15000)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(url)
        def fits():
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
        p.wait_for_selector('#branches button')
        expect(p.locator('#heading')).to_have_text('Computers')
        assert '86,481' in p.inner_text('#kpis')
        fits()
        p.locator('#guide').screenshot(path=f'browser-checks/guide-{width}.png')
        p.click('#pin')
        p.get_by_role('button',name='Video games',exact=True).click()
        assert 'Computers' in p.inner_text('#versus') and '22,595' in p.inner_text('#kpis')
        assert 'compare=1356' in p.get_attribute('#permalink','href')
        p.fill('#query','halifax')
        assert p.locator('#branches button').count()>0
        p.get_by_role('button',name='Halifax',exact=True).first.click()
        assert '666' in p.inner_text('#kpis')
        with p.expect_download() as download:p.click('#csv')
        assert 'Halifax' in download.value.path().read_text()
        p.fill('#host','https://www.angelfire.com/sample')
        p.click('#look button')
        expect(p.locator('#answer')).to_contain_text('23,347',timeout=15000)
        assert '2,132' in p.inner_text('#answer')
        fits()
        p.locator('#answer .match').first.click()
        p.fill('#host','javascript:alert(1)')
        p.click('#look button')
        assert 'Enter a hostname' in p.inner_text('#answer')
        p.goto(url+'#branch=2988&compare=1356')
        expect(p.locator('#heading')).to_have_text('Video Games')
        p.get_by_role('button',name='All topics',exact=True).first.click()
        expect(p.locator('#kpis')).to_contain_text('3,789,421')
        p.click('#next')
        assert 'Page 2' in p.inner_text('#page')
        assert not errors,errors
        fits()
        p.close()
    browser.close()
server.shutdown()
