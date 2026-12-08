from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    edge=Path(os.environ.get("PROGRAMFILES(X86)",r"C:\Program Files (x86)"))/"Microsoft/Edge/Application/msedge.exe"
    browser=p.chromium.launch(headless=True,executable_path=str(edge) if edge.exists() else None)
    page=browser.new_page(viewport={"width":390,"height":844})
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    for lang in ["it","en","fr","es"]:
        page.goto((root/"docs/index.html").as_uri()+"?lang="+lang)
        assert page.locator("html").get_attribute("lang")==lang
        assert page.locator("#cells button").count()==9
        names=page.locator("#cells button b").all_text_contents()
        assert len(set(names))==9
        for i in range(9):
            page.locator("#cells button").nth(i).click()
            assert page.locator("#story h3").inner_text()==names[i]
        for i,k in enumerate([0,2,4]):
            page.locator("#presets button").nth(i).click()
            assert page.locator("#result").inner_text()==names[k]
        page.locator("#presets button").nth(3).click()
        assert page.locator("#cells .active").count()==0
        for i in range(4):
            page.locator("#routes button").nth(i).click()
            assert page.locator("#timeline li").count()==3
            assert page.locator("#routeDiagram rect").count()==9
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        assert page.locator("#languages button").count()==4
        print(lang,"9 scenarios, 4 presets, 4 pathways, mobile layout OK")
    assert not errors,errors
    browser.close()
print("All browser checks passed")
