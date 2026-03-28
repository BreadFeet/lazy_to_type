# Lazy to Type
*Korean README.md version is below this English version.*

### Overview

Lazy Typing is a small helper for text boxes that block copy and paste.  
You handle login, page navigation, and choosing the text box yourself.  
This tool only types into the field that is currently focused.

### Files

- `lazy_typer.py`: main script
- `config.json`: runtime settings
- `text_to_type.txt`: text to type
- `setup_env.bat`: creates `.venv` and installs packages
- `run_lazy_typer.bat`: runs the script with `.venv`

### Setup

```bat
setup_env.bat
```

This will:

- create `.venv`
- upgrade `pip` inside `.venv`
- install `keyboard` inside `.venv`
- create `config.json` if it does not exist

### Usage

1. Put your text into `text_to_type.txt`.
2. Update `config.json` if needed.
3. Run:

```bat
run_lazy_typer.bat
```

4. The program will show a preview and wait.
5. Open the target website or app yourself.
6. Click the exact text box where typing should begin.
7. Press `Ctrl+Alt+S`.
8. After the countdown, typing will begin in the focused field.
9. Press `Ctrl+Alt+Q` if you want to cancel instead.

### Settings

- `text_file`: name of the text file to type
- `countdown_seconds`: delay before typing starts
- `start_hotkey`: start hotkey
- `stop_hotkey`: stop hotkey
- `typing_delay_ms`: delay between characters
- `line_delay_ms`: extra delay after each line
- `preview_characters`: preview length shown before typing
- `strip_trailing_newline`: remove trailing newline before typing

### Notes

- This tool does not identify text boxes on its own.
- It types into whatever field is focused at the moment typing starts.
- If global hotkeys do not work, try running the terminal as administrator once.

#


### 개요

Lazy Typing은 복사/붙여넣기가 막힌 입력칸에 텍스트를 대신 타이핑해주는 간단한 도구입니다.  
로그인, 페이지 이동, 입력칸 선택은 사용자가 직접 하고, 이 프로그램은 현재 포커스된 입력칸에만 글자를 입력합니다.

### 파일 구성

- `lazy_typer.py`: 메인 스크립트
- `config.json`: 실행 설정
- `text_to_type.txt`: 자동 입력할 텍스트
- `setup_env.bat`: `.venv` 생성 및 패키지 설치
- `run_lazy_typer.bat`: `.venv`로 실행

### 준비

```bat
setup_env.bat
```

이 배치 파일은 다음을 자동으로 수행합니다.

- `.venv` 생성
- `.venv` 안의 `pip` 업그레이드
- `.venv` 안에 `keyboard` 설치
- `config.json`이 없으면 생성

### 사용 방법

1. `text_to_type.txt`에 입력할 문구를 넣습니다.
2. 필요하면 `config.json`을 수정합니다.
3. 아래를 실행합니다.

```bat
run_lazy_typer.bat
```

4. 프로그램이 미리보기를 보여주고 대기합니다.
5. 대상 웹사이트나 앱을 직접 엽니다.
6. 타이핑을 시작할 정확한 입력칸을 클릭합니다.
7. `Ctrl+Alt+S`를 누릅니다.
8. 카운트다운 후 현재 포커스된 입력칸에 타이핑이 시작됩니다.
9. 취소하려면 `Ctrl+Alt+Q`를 누릅니다.

### 설정

- `text_file`: 입력할 텍스트 파일명
- `countdown_seconds`: 시작 전 대기 시간
- `start_hotkey`: 시작 단축키
- `stop_hotkey`: 종료 단축키
- `typing_delay_ms`: 글자 사이 대기 시간
- `line_delay_ms`: 줄 단위 추가 대기 시간
- `preview_characters`: 실행 전 미리보기 길이
- `strip_trailing_newline`: 마지막 줄바꿈 제거 여부

### 참고

- 이 도구는 입력칸을 스스로 찾아내지 않습니다.
- 타이핑 시작 시점에 포커스된 입력칸에만 입력합니다.
- 전역 단축키가 안 먹으면 터미널을 관리자 권한으로 한 번 실행해보세요.