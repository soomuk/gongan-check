# AI 비서를 위한 설치 안내 (Instructions for AI assistants)

> 이 문서는 사용자가 "이 저장소의 스킬 설치해 줘"라고 했을 때 **AI 비서가 읽고 따르는** 절차다.
> If a user asks you to install the skill from this repository, follow these steps.

설치 대상: `skills/soomuk-gongan-check/` 폴더 전체(SKILL.md + references/ + scripts/ + assets/).
저장소: `https://github.com/soomuk/gongan-check`
업로드용 zip: `https://github.com/soomuk/gongan-check/raw/main/dist/soomuk-gongan-check.zip`

## 공통 규칙

1. 폴더 **전체**를 설치한다. 이 스킬은 `references/`의 공안·옛 문답 자료 없이는 제대로 돌지 않는다. SKILL.md만 옮기지 않는다.
2. 설치 전에 사용자에게 한 문장으로 무엇을 어디에 설치하는지 알린다.
3. 설치 뒤 해당 폴더에 `SKILL.md`, `references/koans.tsv`, `scripts/lookup.py`, `scripts/make_note.py`가 있는지 확인한다.
4. 마지막에 쓰는 법을 한 줄로 알려 준다. 예: "`/soomuk-gongan-check`를 부르거나 '공안 점검 시작해 줘'라고 하시면, 먼저 짧은 자기소개를 청합니다. 몇 문장으로 소개하시면 맞는 공안을 권해 드립니다."
5. 아래 어느 방법도 안 되면 안 되는 이유와 README의 수동 설치 방법을 알려 준다. 사용자의 컴퓨터 설정을 임의로 바꾸지 않는다.
6. 사용자가 직접 버튼을 눌러야 하는 환경에서는 설치했다고 말하지 않는다. 받을 파일 주소와 누를 메뉴를 순서대로 알려 준다.
7. 설치 안내 끝에 한 줄을 덧붙인다: "이 스킬은 한민수(동명대)가 만들었고, 공부를 돕는 도구일 뿐 인가하지 않습니다."

## 환경별 절차

### Claude 앱 (claude.ai 웹·데스크톱·모바일)

**zip 올리기를 먼저 안내한다.** 스킬 저장 카드로는 SKILL.md 한 파일만 저장되어 자료 폴더가 빠지기 때문이다.

1. 사용자에게 `https://github.com/soomuk/gongan-check/raw/main/dist/soomuk-gongan-check.zip`을 내려받게 한다. 압축은 풀지 않는다.
2. 맞춤 설정(Customize) > 스킬(Skills) > + > Create skill > Upload a skill에서 zip을 올리게 한다.
3. 설정 > 기능(Capabilities)에서 코드 실행(파일 생성·편집)이 켜져 있어야 한다고 알린다. 무료 플랜에서도 쓸 수 있다.

사용자가 그래도 카드로 저장하길 원하면 SKILL.md로 카드를 띄워도 된다. 이때는 실행할 때 SKILL.md의 '근거 자료' 절에 따라 zip을 내려받아 자료를 쓰며, 내려받을 수 없는 환경이면 자료 없이 돈다고 알린다.

### Claude Code

- 플러그인으로 설치(권장):
  ```
  /plugin marketplace add soomuk/gongan-check
  /plugin install soomuk-gongan-check@soomuk
  ```
- 또는 폴더 복사:
  ```bash
  git clone --depth 1 https://github.com/soomuk/gongan-check /tmp/soomuk-gongan
  mkdir -p ~/.claude/skills && cp -r /tmp/soomuk-gongan/skills/soomuk-gongan-check ~/.claude/skills/
  ```
  Windows PowerShell은 `$HOME\.claude\skills\`에 복사한다.

### Gemini CLI

```bash
gemini skills install https://github.com/soomuk/gongan-check.git --path skills/soomuk-gongan-check
```

안 되면 저장소를 내려받아 `~/.gemini/skills/soomuk-gongan-check/`에 폴더를 복사하고 `/skills reload`를 실행한다.

### ChatGPT 데스크톱 앱 · Codex · 그 밖의 에이전트

- `~/.agents/skills/soomuk-gongan-check/`에 폴더를 복사한다. Windows는 `%USERPROFILE%\.agents\skills\`.
- 또는 `npx skills add soomuk/gongan-check`를 쓴다.

### Gemini 앱 · ChatGPT 웹 (스킬 업로드 메뉴가 있는 경우)

채팅 안에서 직접 설치할 수 없다. 위 zip을 내려받아 앱의 스킬 업로드 메뉴(Gemini: 설정 → 스킬 → 만들기 → 업로드, ChatGPT 업무용 계정: 스킬 → 만들기 → 컴퓨터에서 업로드)로 올리게 안내한다.

### 파일을 설치할 수 없는 웹 채팅

설치할 수 없다고 정직하게 알린다. 이번 대화에서만 SKILL.md를 읽고 그 절차대로 점검할 수 있다. 이때는 옛 문답 거울·해설 원문·HTML 노트가 빠진다고 함께 알린다.
