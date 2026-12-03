#!/usr/bin/env python3
"""공안 찾기·옛 문답 거울 꺼내기.

  python3 lookup.py 趙州狗子          # 이름·칙 번호(無門1, 碧巖45, 從容69)·K번호·본칙 글자로 찾기
  python3 lookup.py K001 --mirror A6   # 그 칙에서 해당 답 유형(A6 등)에 스승이 보인 반응 예
  python3 lookup.py K001 --mirror any  # 답 유형 가리지 않고 예를 더 보기
  python3 lookup.py K001 --commentary  # 해설 모드용 원문: 無門曰·無門頌, 雪竇頌, 天童頌
  python3 lookup.py K001 --match "有無俱不立"  # 사용자의 답과 비슷한 옛 답(본칙 답어·옛 문답)과 그때 스승의 반응
"""
import csv, os, re, sys

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references')
csv.field_size_limit(10 ** 7)


def rows(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def norm(s):
    return re.sub(r'[\s·・,，。:：『』「」]', '', s).replace('碧岩', '碧巖').replace('从容', '從容').replace('无门', '無門').replace('無門關', '無門').replace('碧巖錄', '碧巖').replace('從容錄', '從容')


def find(q):
    K = rows('koans.tsv'); qn = norm(q)
    exact = [k for k in K if qn == k['kid'] or qn in [norm(x) for x in k['label'].split('·')] or qn == norm(k['name'])]
    if exact:
        return exact
    return [k for k in K if qn in norm(k['name']) or qn in norm(k['label']) or qn in norm(k['ben']) or any(qn and qn in norm(x) for x in k['search_keys'].split(';'))]


def commentary(k):
    C = [c for c in rows('commentary.tsv') if c['kid'] == k['kid']]
    print(f"[{k['kid']}] {k['label']}  {k['name']}")
    print('本則:', k['ben'])
    if not C:
        print('\n(이 공안은 無門曰·頌, 雪竇頌, 天童頌 자료가 없다. 본칙과 출전만으로 설명한다.)')
        return
    for c in C:
        print(f"\n〔{c['source']}〕 {c['case']} ({c['file']})\n{c['text']}")


def curated(k, mirror=None):
    C = [m for m in rows('mirror_curated.tsv') if m['kid'] == k['kid']]
    if mirror and mirror != 'any':
        C = sorted(C, key=lambda m: m['answer_type'] != mirror)
    return C


SPK = re.compile(r'^(?:僧|進|學人|學|對|拙|予|余|牛|師|丈|祖|宿|翁|人|壽皇|法|陵|州|門)?(?:云|曰|問)[。：:]?')


def grams(s):
    s = SPK.sub('', re.sub(r'[\s\W_]', '', s))
    return s, {s[i:i + 2] for i in range(len(s) - 1)} or ({s} if s else set())


def sim(a, b):
    sa, ga = grams(a); sb, gb = grams(b)
    if not sa or not sb:
        return 0.0
    if sa == sb:
        return 1.0
    if len(sa) <= 2 or len(sb) <= 2:
        return 0.0
    inter = len(ga & gb)
    return max(2 * inter / (len(ga) + len(gb)), inter / len(ga) if len(sa) >= 4 else 0)


def match(k, ans):
    print(f"[{k['kid']}] {k['name']} — 답: {ans}")
    hit = [p for p in k['answer_phrases'].split(';') if p and sim(ans, p) >= .8]
    if hit:
        print('본칙 답어와 같음:', ', '.join(hit), '→ 본칙의 말을 되뇐 것(A2, D20·D12)일 수 있다.')
    rows_ = []
    for m in rows('mirror_curated.tsv'):
        rows_.append(('고른', m['kid'], m['answer_type'], m['reaction'], m['student'], m['master'], m['work'], m['file']))
    for m in rows('mirror.tsv'):
        rows_.append(('자동', m['kid'], m['answer_type'], m['reaction'], m['student'], m['master'], m['work'], m['file']))
    seen = set(); same, other = [], []
    for r in rows_:
        s = sim(ans, r[4])
        key = (grams(r[4])[0], grams(r[5])[0])
        if s < .5 or key in seen:
            continue
        seen.add(key)
        (same if r[1] == k['kid'] else other).append((s,) + r)
    same.sort(reverse=True); other.sort(reverse=True)
    if not same and not other:
        print('옛 문답에서 글자가 비슷한 답을 찾지 못했다. 우리말 답이면 아래 옛 답들과 뜻으로 견준다:')
        for m in curated(k):
            print(f"  [{m['answer_type']}→{m['reaction']}] 學: {m['student']} → 師: {m['master']}  풀이: {m['gloss_ko']}")
    for title, L, n in (('이 공안의 옛 문답', same, 4), ('다른 공안의 옛 문답(남의 선어를 빌렸는지)', [x for x in other if x[0] >= .7], 3)):
        if L:
            print(title + ':')
            for s, src, kid, a, f, st, ms, w, fi in L[:n]:
                print(f"  유사 {s:.2f} [{kid} {a}→{f}] 學: {st} → 師: {ms}  ({w} {fi})")
    R = [r for r in rows('reactions.tsv') if r['kid'] == k['kid']]
    if R:
        print('(답 유형별로 옛 스승이 보인 반응 경향은 lookup.py', k['kid'], '로 본다.)')


def show(k, mirror=None, n=6):
    print(f"[{k['kid']}] {k['label']}  {k['name']}  (옛 문답 {k['n_dialogs']}건)")
    print('本則:', k['ben'])
    if k['answer_phrases']:
        print('본칙 구절(그대로 되뇌면 A2):', k['answer_phrases'])
    g = [r for r in rows('guide.tsv') if r['kid'] == k['kid']]
    if g:
        g = g[0]
        print('\n드는 자리:', g['hwadu_point'])
        print('장면:', g['scene_ko'])
        print('다음 물음(勘驗):', g['next_probe'])
        print('조심할 오해:', g['misreadings'])
    C = curated(k, mirror)
    if C:
        print('\n고른 옛 문답 거울 (먼저 쓴다):')
        for m in C:
            q = f"問: {m['question']} " if m['question'] else ''
            print(f"  [{m['answer_type']}→{m['reaction']}] {q}學: {m['student']} → 師: {m['master']}")
            print(f"     풀이: {m['gloss_ko']}  ({m['work']} {m['file']})")
    R = [r for r in rows('reactions.tsv') if r['kid'] == k['kid']]
    if not R:
        if C:
            print('\n(이 공안은 반응 분포 자료가 없다. 위의 고른 거울만 쓴다.)')
        else:
            print('\n(이 공안은 옛 문답 자료가 없다. 반응 분포와 거울 없이 진행한다.)')
        return
    print('\n스승이 공안을 내민 장면, 답 유형별 첫 반응(보정한 분포):')
    for r in R:
        if r['answer_type'] in ('A1', 'A2', 'A4', 'A5', 'A6', 'A9', 'A10', 'A11'):
            print(f"  {r['answer_type']} (이 칙 표본 {r['n_this_koan']}): {r['top_reactions']}")
    M = [m for m in rows('mirror.tsv') if m['kid'] == k['kid']]
    if mirror and mirror != 'any':
        M = [m for m in M if m['answer_type'] == mirror] or M
    print(f"\n자동으로 뽑은 옛 문답 (scene T=스승이 내민 장면, S=학인이 물은 장면, R=재연; 전체 {len(M)}건 중 {min(n, len(M))}건):")
    for m in M[:n]:
        print(f"  [{m['scene']}{m['turn']} {m['answer_type']}→{m['reaction']}] {m['student']} → {m['master']}  ({m['work']} {m['file']})")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(0)
    q = sys.argv[1]; mirror = None; n = 6
    com = '--commentary' in sys.argv
    ans = sys.argv[sys.argv.index('--match') + 1] if '--match' in sys.argv else None
    if '--mirror' in sys.argv:
        mirror = sys.argv[sys.argv.index('--mirror') + 1]; n = 10
    hits = find(q)
    if not hits:
        print('찾지 못함. 이름을 바꾸거나 본칙의 글자 몇 자로 다시 찾는다. 210개 밖의 공안이면 references 자료 없이 진행한다.')
    elif len(hits) > 1 and norm(q) not in [h['kid'] for h in hits]:
        print(f'후보 {len(hits)}개:')
        for h in hits[:15]:
            print(f"  {h['kid']} {h['label']} {h['name']} — {h['ben'][:40]}")
        if len(hits) == 1 or len(hits) <= 3:
            print(); show(hits[0], mirror, n)
    elif ans:
        match(hits[0], ans)
    elif com:
        commentary(hits[0])
    else:
        show(hits[0], mirror, n)
