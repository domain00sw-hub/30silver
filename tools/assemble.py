# web/index.html → 앱용 app.html (인터넷 없이 돌도록 웹폰트 줄 제거, 상태바 색 연결)
import pathlib, re
r = pathlib.Path(__file__).resolve().parent.parent
s = (r/"web/index.html").read_text(encoding="utf-8")
s = re.sub(r'<link rel="(preconnect|stylesheet)" href="https://fonts\.googleapis\.com[^>]*>\n?', "", s)
old = 'function all(){ home();'
assert s.count(old) == 1
s = s.replace(old, 'function all(){ try { window.Android && Android.setBar("#f3faf6"); } catch(e) {} home();')
(r/"app/src/main/assets/app.html").write_text(s, encoding="utf-8")
print("ok", len(s))
