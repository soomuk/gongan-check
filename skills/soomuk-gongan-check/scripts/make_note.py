#!/usr/bin/env python3
"""참구 노트를 HTML 파일로 만든다.

  python3 make_note.py note.json 출력폴더_또는_파일.html

note.json 예:
  {"date": "2026-12-03", "done": 2, "kid": "K090",
   "koan_ko": "만법귀일 (만 가지가 하나로 돌아가다)", "source_ko": "벽암록 45칙",
   "place": "●○○○ 멂 · 머리로 푼 답",
   "caught": ["옛 구절 끌어오기", "뜻풀이"],
   "question": "등식을 지우고 나면, 하나는 어디로 돌아가는가",
   "next": "답을 만들지 말고 '하나는 어디로' 하나만 품고 지내기"}

kid가 있으면 공안 이름·출전·드는 자리는 references에서 채운다(직접 koan, source, point를 주면 그것을 쓴다).
글꼴: assets/note_font.woff2(Noto Serif CJK KR 부분집합, SIL OFL)를 노트에 쓰인 글자만 다시 잘라 넣고,
fontTools·brotli가 없으면 통째로 넣는다. 어느 쪽이든 인터넷 없이 아이폰·안드로이드에서 같게 보인다.
"""
import base64, csv, datetime, html, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
csv.field_size_limit(10 ** 8)
BOOK = {'無門': '無門關', '碧巖': '碧巖錄', '從容': '從容錄'}


def ref(kid):
    out = {}
    with open(os.path.join(ROOT, 'references', 'koans.tsv'), encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['kid'] == kid:
                out['koan'] = r['name']
                parts = []
                for p in r['label'].split('·'):
                    p = p.strip(); m = re.match(r'(無門|碧巖|從容)(\d+)$', p)
                    parts.append(f'{BOOK[m.group(1)]} 第{m.group(2)}則' if m else p)
                out['source'] = ' · '.join(parts)
    with open(os.path.join(ROOT, 'references', 'guide.tsv'), encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['kid'] == kid:
                out['point'] = r['hwadu_point']
    return out


def font_uri(text):
    raw = open(os.path.join(ROOT, 'assets', 'note_font.woff2'), 'rb').read()
    try:
        from fontTools import subset
        from fontTools.ttLib import TTFont
        f = TTFont(io.BytesIO(raw))
        o = subset.Options(); o.flavor = 'woff2'; o.layout_features = ['*']
        s = subset.Subsetter(o)
        s.populate(text=text + '0123456789·:/—「」『』()①②'); s.subset(f)
        b = io.BytesIO(); f.flavor = 'woff2'; f.save(b); raw = b.getvalue()
    except Exception:
        pass  # 부분집합을 못 만들면 통째로 넣는다
    return 'data:font/woff2;base64,' + base64.b64encode(raw).decode()


CSS = """
@font-face{font-family:'Gongan Serif';src:url(%FONT%) format('woff2');font-weight:400;font-display:swap}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
body{margin:0;background:#ece5d6;color:#2b2622;font-family:'Gongan Serif','Noto Serif KR','Noto Serif CJK KR',serif;font-size:16px;line-height:1.75;word-break:keep-all;overflow-wrap:anywhere}
.wrap{max-width:600px;margin:0 auto;padding:28px 16px 40px}
.card{position:relative;background:#faf6ec;border:1px solid #d9cfba;border-radius:6px;padding:30px 24px 24px;box-shadow:0 1px 0 #fff inset,0 6px 20px rgba(60,45,25,.10)}
.card:before{content:"";position:absolute;inset:8px;border:1px solid #e6dcc7;border-radius:3px;pointer-events:none}
.kicker{font-size:13px;letter-spacing:.3em;color:#8a7d68;margin:0 0 6px}
.seal{position:absolute;top:24px;right:22px;width:46px;height:46px;border:2px solid #a5362b;border-radius:4px;color:#a5362b;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:700;transform:rotate(-4deg);opacity:.9}
h1{font-size:30px;line-height:1.3;margin:0 64px 6px 0;font-weight:700;letter-spacing:.04em}
.src{font-size:14px;color:#6d6252;margin:0 0 16px}
.meta{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;font-size:14px;color:#5a5044;padding:10px 0 16px;border-bottom:1px solid #e2d8c3;margin-bottom:6px}
.dots{display:inline-flex;gap:5px;vertical-align:middle;margin-left:4px}
.dots i{width:10px;height:10px;border-radius:50%;border:1.5px solid #a5362b;display:inline-block}
.dots i.on{background:#a5362b}
.row{padding:14px 0;border-bottom:1px dashed #ddd2bc}
.row:last-of-type{border-bottom:0}
.lab{font-size:13px;letter-spacing:.12em;color:#8a7d68;margin-bottom:2px}
.val{font-size:17px}
.val ul{margin:0;padding-left:1.1em}
.q{margin:18px 0 6px;background:#f3ecdc;border-left:4px solid #a5362b;border-radius:0 4px 4px 0;padding:14px 16px}
.q .val{font-size:20px;line-height:1.6;font-weight:700}
.foot{margin-top:20px;font-size:14px;color:#5a5044}
.foot p{margin:0 0 10px}
button{font:inherit;font-size:15px;background:#2b2622;color:#faf6ec;border:0;border-radius:4px;padding:9px 16px;cursor:pointer}
button:active{opacity:.8}
textarea{width:100%;margin-top:10px;min-height:150px;font:inherit;font-size:14px;line-height:1.6;color:#3a332c;background:#fffdf7;border:1px solid #d9cfba;border-radius:4px;padding:10px;resize:vertical}
.credit{text-align:center;font-size:13px;color:#8a7d68;margin-top:18px}
@media (max-width:420px){.card{padding:26px 18px 20px}h1{font-size:26px}.seal{width:40px;height:40px;font-size:21px;right:16px}.q .val{font-size:18px}}
"""


def build(d):
    if d.get('kid'):
        for k, v in ref(d['kid']).items():
            d.setdefault(k, v)
    d.setdefault('date', datetime.date.today().isoformat())
    limit = int(d.get('limit', 2)); done = int(d.get('done', limit))
    caught = d.get('caught') or ['따로 걸린 자리 없음']
    if isinstance(caught, str): caught = [caught]
    e = html.escape
    title = d.get('koan_ko') or d.get('koan', '')
    han = d.get('koan', '') if d.get('koan_ko') else ''
    src = d.get('source_ko') or d.get('source', '')
    text = '\n'.join([
        '── 참구 노트 ──',
        f"날짜: {d['date']} · 오늘 점검 {done}/{limit}",
        f"공안: {title}{(' · ' + han) if han else ''} · {src}  {d.get('kid','')}".rstrip(),
        f"드는 자리: {d.get('point','')}",
        *([f"화두와의 거리: {d['place']}"] if d.get('place') else []),
        f"오늘 걸렸던 자리: {' → '.join(caught)}",
        f"오늘의 물음: {d.get('question','')}",
        f"다음에 들 자리: {d.get('next','')}",
        '── 다음에 이 노트를 붙여 넣어 주시면 이어서 점검합니다 ──'])
    dots = ''.join(f'<i class="{"on" if i < done else ""}"></i>' for i in range(limit))
    body = f"""<div class="wrap"><div class="card">
<div class="seal">參</div>
<p class="kicker">參究 노트</p>
<h1>{e(title)}</h1>
<p class="src">{(e(han) + ' · ') if han else ''}{e(src)}{' · ' + e(d['kid']) if d.get('kid') else ''}</p>
<div class="meta"><span>{e(d['date'])}</span><span>오늘 점검 {done}/{limit}<span class="dots">{dots}</span></span></div>
<div class="row"><div class="lab">드는 자리</div><div class="val">{e(d.get('point',''))}</div></div>
{('<div class="row"><div class="lab">화두와의 거리</div><div class="val">' + e(d['place']) + '</div></div>') if d.get('place') else ''}
<div class="row"><div class="lab">오늘 걸렸던 자리</div><div class="val">{' → '.join(e(c) for c in caught)}</div></div>
<div class="q"><div class="lab">오늘의 물음</div><div class="val">{e(d.get('question',''))}</div></div>
<div class="row"><div class="lab">다음에 들 자리</div><div class="val">{e(d.get('next',''))}</div></div>
<div class="foot"><p>다음에 이 파일을 첨부하시거나, 아래 글을 복사해 붙여 넣으시면 이어서 점검합니다.</p>
<button id="cp" type="button">노트 글 복사</button>
<textarea id="tx" readonly>{e(text)}</textarea></div>
</div><p class="credit">공안 점검 · 한민수(동명대)</p></div>
<script type="application/json" id="note-data">{json.dumps(d, ensure_ascii=False).replace('</', '<\\/')}</script>
<script>
document.getElementById('cp').onclick=function(){{var t=document.getElementById('tx'),b=this;
function ok(){{b.textContent='복사했습니다';setTimeout(function(){{b.textContent='노트 글 복사'}},1600)}}
try{{navigator.clipboard.writeText(t.value).then(ok,function(){{t.select();document.execCommand('copy');ok()}})}}
catch(x){{t.select();try{{document.execCommand('copy');ok()}}catch(y){{}}}}}};
</script>"""
    used = re.sub(r'<[^>]+>', '', body) + text
    css = CSS.replace('%FONT%', font_uri(used))
    page = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>참구 노트 · {e(title)} · {e(d['date'])}</title>
<style>{css}</style></head><body>
{body}
</body></html>"""
    return page, text


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(0)
    d = json.load(open(sys.argv[1], encoding='utf-8'))
    out = sys.argv[2]
    if os.path.isdir(out) or out.endswith('/'):
        os.makedirs(out, exist_ok=True)
        out = os.path.join(out, f"참구노트_{d.get('date', datetime.date.today().isoformat())}_{d.get('kid', 'note')}.html")
    page, text = build(d)
    with open(out, 'wb') as f:
        f.write(b'\xef\xbb\xbf' + page.encode('utf-8'))
    print(out, os.path.getsize(out), 'bytes')
