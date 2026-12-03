<p align="center"><img src=".claude-plugin/icon.png" width="160" alt="soomuk-gongan-check"></p>

# soomuk/gongan-check — 선(禪) 공안 점검 AI 스킬

**제작** 한민수(동명대) · **라이선스** 스킬은 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ko), 중국 원문은 [CBETA](https://cbeta.org)(CC BY-NC-SA 3.0 TW), 한국·일본 문답은 『韓國佛教全書』(H)·『大正藏』(T) 인용

> [!NOTE]
> **이 스킬은 스승이 아닙니다.** 공부를 돕는 AI 도구일 뿐, 인가(印可)하지 않습니다. 지도는 직접 만나 점검하는 스승께 받으십시오. 자세한 내용은 [NOTICE.md](NOTICE.md)를 보세요.

> **AI 비서에게**: 사용자가 이 저장소의 스킬을 설치해 달라고 하면 [INSTALL_FOR_AI.md](INSTALL_FOR_AI.md)를 따르세요.

## soomuk-gongan-check: 공안에 답하고 점검받기

공안(화두) 하나를 들고 직접 답해 보면, AI가 그 답이 어디에 걸렸는지 짚어 줍니다. 그다음 답을 알려 주지 않고 다시 의심하도록 물음을 되돌려 줍니다.

- **자기소개로 시작**: 짧게 자기소개를 하면, 말하는 결에서 빠지기 쉬운 습관을 읽어 맞는 공안을 권합니다. 이미 드는 화두가 있으면 그대로 점검합니다.
- **공안 210개**: 『무문관』 48칙·『벽암록』 100칙·『종용록』 100칙(겹치는 것을 합쳐 203개)에 한국 선원에서 많이 드는 **이뭣고**와 **父母未生前**, 세 책 밖에서 널리 드는 **喫茶去·板齒生毛·東山水上行·婆子燒庵·西江水**를 더했습니다. 칙마다 드는 자리, 흔한 오해, 다음 물음이 있습니다.
- **짧은 점검**: 응답은 여섯 줄 안팎입니다.
  - **【화두와의 거리】** ●○○○ 머리로 푼 답 · ●●○○ 남의 말을 옮긴 답 · ●●●○ 꾸며 낸 답 · ●●●● 바로 나온 답
  - **【한마디】** 옛 스승의 반응 결을 따른 한 줄
  - **【걸린 자리】** 답의 어느 말이 어떤 병통(24가지)에 걸렸는지
  - **【옛 문답의 거울】** 같은 공안의 옛 문답 한 대목과 우리말 풀이
  - **【다시 의심해 보기】** 붙잡은 것을 내려놓게 하는 물음 하나
- **옛 답과 견주기**: 내 답이 옛 문답의 답과 같으면 알려 주고, 그때 스승이 어떻게 반응했는지 보여 줍니다(중국·한국·일본 옛 문답 약 3,300건).
- **하루 두 번**: 옛 선원의 입실처럼 점검은 하루 두 번까지입니다. 의정(疑情)은 점검과 점검 사이에 혼자 드는 시간에 자랍니다.
- **참구 노트**: 마칠 때 한지 빛 카드 한 장짜리 HTML 노트를 줍니다. 다음에 이 파일을 첨부하면 이어서 점검합니다.
- **존댓말과 친절함**: 棒·喝이나 거친 꾸짖음은 쓰지 않습니다. 걸린 자리는 분명히 짚되 정중하게 말합니다.
- **해설 모드**: 원하면 점검을 멈추고 無門曰·無門頌·雪竇頌·天童頌 원문을 근거로 공안을 문헌학적으로 설명합니다.
- **하지 않는 일**: 인가("맞다", "깨쳤다"), 공안의 뜻풀이(점검 중), 거친 말.

---

## 설치하기

### Claude 채팅에서 설치 (가장 쉬운 방법)

Claude 웹·데스크톱·모바일 앱의 채팅창에 이렇게 입력합니다.

```
https://github.com/soomuk/gongan-check 저장소의 soomuk-gongan-check 스킬을 설치해줘
```

Claude가 아래 zip 파일과 올리는 순서를 안내합니다. 이 스킬은 공안·옛 문답 자료 폴더가 함께 있어야 제대로 돌기 때문에, 채팅의 스킬 저장 카드(본문 한 파일만 저장됨)보다 **zip 올리기**를 권합니다.

### zip 파일 하나 올리기 (Claude·Gemini·ChatGPT 공통)

**① 파일 받기** → [soomuk-gongan-check.zip 바로 내려받기](https://github.com/soomuk/gongan-check/raw/main/dist/soomuk-gongan-check.zip) (압축은 풀지 마세요)

**② 쓰시는 AI에서 올리기**

| 쓰는 AI | 누를 곳 |
|---|---|
| **Claude** (웹·데스크톱) | 맞춤 설정(Customize) → 스킬(Skills) → **+** → Create skill → **Upload a skill** → zip 선택. 설정 → 기능(Capabilities)에서 코드 실행이 켜져 있어야 합니다. **무료 플랜에서도 쓸 수 있습니다.** |
| **Gemini** (gemini.google.com 웹, Mac 앱) | 설정(Settings) → 스킬(Skills) → 만들기(Create) → **업로드(Upload)** → zip 선택. 폰 앱에서는 올리기가 안 되고, 올린 뒤에는 폰에서도 쓸 수 있습니다. |
| **ChatGPT** (Business·Enterprise·Edu 등 업무용 계정) | 사이드바의 스킬(Skills) → 만들기(Create) → **컴퓨터에서 업로드(Upload from your computer)** → zip 선택. |

**③ 쓰기** → 채팅창에 `/soomuk-gongan-check`를 불러오고, **자기소개**부터 하면 됩니다. 아래 '쓰는 법'을 보세요.

---

## 개발 도구에 설치하기 (명령어)

### Claude

**Claude Code**

```
/plugin marketplace add soomuk/gongan-check
/plugin install soomuk-gongan-check@soomuk
```

### Gemini

**Gemini CLI**

```bash
gemini skills install https://github.com/soomuk/gongan-check.git --path skills/soomuk-gongan-check
```

설치 뒤 세션에서 `/skills reload`를 입력합니다.

### ChatGPT

**ChatGPT 데스크톱 앱 · Codex**

`skills/soomuk-gongan-check` 폴더를 사용자 스킬 폴더 `~/.agents/skills/` 아래에 복사하고 앱을 다시 시작합니다. Windows는 `C:\Users\<사용자>\.agents\skills\`입니다.

### 그 밖의 AI 도구 (Cursor, Copilot, OpenCode 등)

```bash
npx skills add soomuk/gongan-check
```

---

## 쓰는 법

1. **불러오기** — 채팅창에 `/`를 치고 `soomuk-gongan-check`를 고르거나, 그냥 "공안 점검 시작해 줘"라고 합니다.
2. **자기소개** — 스킬이 먼저 짧은 자기소개를 청합니다. 몇 문장이면 됩니다. 온 까닭, 참선 경험, 어려운 물음 앞에서의 습관 같은 것을 적으면 공부의 결에 맞는 공안을 권합니다. 이미 드는 화두가 있으면 알려 주세요. 그 화두로 점검합니다.
   ```
   공안 점검을 시작하고 싶습니다. 저는 회사 다니는 40대이고 명상 앱으로 하루 10분씩 앉습니다. 화두는 처음이고, 어려운 물음을 만나면 보통 책부터 찾아봅니다.
   ```
3. **공안 고르기** — 권하는 공안 하나와 다른 선택지 둘 가운데 하나를 고릅니다. 처음부터 공안을 정해 와도 됩니다.
4. **한 마디 답하기** — 풀이하지 말고 한 마디로 답합니다. 몸짓은 괄호 안에 적습니다. 예: `無!`, `(손뼉을 친다)`
5. **점검받기** — 【화두와의 거리】·【한마디】·【걸린 자리】·【옛 문답의 거울】·【다시 의심해 보기】로 짧게 돌려받습니다. 점검은 **하루 두 번**까지입니다.
6. **참구 노트** — 두 번째 점검 뒤 HTML 노트를 받습니다. 다음 날 그 파일을 첨부하거나 노트 글을 붙여 넣으면 자기소개 없이 이어서 점검합니다.

다른 예:

```
조주 무자에 답해 볼게요. 無!
```
```
이뭣고를 들고 있습니다. 점검해 주세요.
```

## 알아 두실 점

- **AI의 한계**: 걸린 자리와 화두와의 거리는 AI가 글을 보고 가늠한 것이라 틀릴 수 있습니다. 쓰는 모델에 따라 정밀도가 다릅니다.
- **하루 두 번**: 스킬은 아무것도 저장하지 않습니다. 새 대화에서 노트 없이 오면 그날 몇 번 점검했는지 알 수 없으니, 하루 두 번은 스스로 지키는 약속입니다.
- **몸과 마음**: 상기, 불면, 현실감이 흐려짐, 심한 불안이 있으면 쉬고 스승이나 전문가의 도움을 받으십시오.
- **무료 플랜**: 쓸 수 있지만, 붐비는 시간에는 하루치 점검 도중에 사용 한도에 걸릴 수 있습니다.

## 폴더 구성

```
skills/soomuk-gongan-check/
├── SKILL.md                 # 점검 절차(자기소개·공안 제시·점검·응답·하루 두 번·참구 노트·해설 모드)
├── LICENSE.txt
├── references/
│   ├── koans.tsv            # 공안 210개(본칙·출전)
│   ├── guide.tsv            # 칙마다 드는 자리·장면·다음 물음·흔한 오해와 典據
│   ├── bingtong.md          # 병통 24가지
│   ├── types.md             # 답 유형 A1–A11, 스승의 반응 F1–F9
│   ├── match.md             # 자기소개에서 결을 읽는 법, 결에 맞는 공안
│   ├── mirror_curated.tsv   # 손으로 고른 옛 문답 95건과 우리말 풀이(한국 『직지』·『선문삼가염송집』 등 포함)
│   ├── mirror.tsv           # 자동 추출한 옛 문답 3,257건(CBETA·SAT·韓佛全)
│   ├── reactions.tsv        # 답 유형별 옛 스승의 반응 분포
│   └── commentary.tsv       # 無門曰·無門頌·雪竇頌·天童頌 원문(해설 모드)
├── scripts/
│   ├── lookup.py            # 공안 찾기, 옛 답 견주기(--match), 해설 원문(--commentary)
│   └── make_note.py         # 참구 노트 HTML 만들기
└── assets/
    ├── note_font.woff2      # 노트용 Noto Serif CJK KR 부분집합
    └── OFL.txt
dist/soomuk-gongan-check.zip # 앱 업로드용
.claude-plugin/              # Claude Code 플러그인 정보
LICENSE · NOTICE.md · CITATION.cff
```

스크립트에는 Python 3.8 이상이 필요합니다. 노트의 글꼴을 작게 넣으려면 `fonttools brotli`가 있으면 좋고, 없어도 노트는 만들어집니다.

## 라이선스

| 대상 | 권리자 | 조건 |
|---|---|---|
| 스킬 지침·스크립트·편찬 자료 | 한민수(동명대) | [CC BY-NC-SA 4.0](LICENSE) |
| 중국 한문 원문(본칙·옛 문답·평창·송고) | CBETA 전자불전집성 | [CC BY-NC-SA 3.0 TW](https://creativecommons.org/licenses/by-nc-sa/3.0/tw/deed.en), 비영리 |
| 한국·일본 옛 문답 인용 | 원전(『韓國佛教全書』, 『大正新脩大藏經』 80–82책) | 연구 목적의 짧은 인용. 출전 표시 |
| 노트 글꼴 | Adobe·Google | SIL OFL 1.1 |

연구에 쓰셨다면 다음처럼 밝혀 주시면 감사하겠습니다.

> 한민수, 「soomuk-gongan-check: 선(禪) 공안 점검 스킬」, v1.0.0, 2026, https://github.com/soomuk/gongan-check

---

### English summary

**soomuk-gongan-check** is an open Agent Skill by Han Minsu (Tongmyong University) for Chan/Seon koan practice. You invoke the skill, introduce yourself in a few sentences, and pick a koan (210 cases: the *Gateless Barrier*, *Blue Cliff Record*, *Book of Serenity*, the Korean hwadu "What is this?" and "Before your parents were born", and five widely used cases outside the three collections), give your own answer, and the AI points out where the answer got caught (24 classical "illnesses"), how far it stands from the hwadu, and how classical masters responded to similar answers — then hands the doubt back to you without explaining the koan. It never certifies awakening. Checks are limited to two per day, and each day ends with a small HTML practice note. Chinese texts come from CBETA (CC BY-NC-SA 3.0 TW); Korean and Japanese dialogues are quoted from the *Hanguk Bulgyo Jeonseo* (H) and the *Taishō* canon vols. 80–82 (T); the skill is CC BY-NC-SA 4.0 (non-commercial). Install in the Claude app by uploading [dist/soomuk-gongan-check.zip](https://github.com/soomuk/gongan-check/raw/main/dist/soomuk-gongan-check.zip) (Customize → Skills → Upload a skill), or with `/plugin marketplace add soomuk/gongan-check` in Claude Code.
