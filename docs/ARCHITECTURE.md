# ARCHITECTURE.md — BHK_lifestory (성수고 피카레스크)

> 최종 분석 기준: `D:\Daesing\visual-novel-BHK\game\` 전수 조사 (`.rpy` 12개, 배경 53개, 캐릭터 스프라이트 20개, 오디오 36개)

---

## 1. 전체 폴더 및 파일 트리 구조

```text
D:\Daesing\visual-novel-BHK\
├── README.md                        # 프로젝트 개요, 챕터 구성 및 실행 안내
├── title.JPG                        # README 상단 타이틀 배너 이미지
├── AGENTS.md                        # 프로젝트 개발 규칙 (포니테일 법칙)
├── docs\
│   └── ARCHITECTURE.md              # 본 문서 (아키텍처 및 에셋 현황)
└── game\
    ├── script.rpy                   # 메인 진입점 (`label start`), 챕터 라우터, 손편지 보너스 엔딩 (`label ending_letter`)
    ├── definition.rpy               # 캐릭터(18명), 전역 변수(4개), 타건음 콜백, 공용 Transform·전환 효과
    ├── options.rpy                  # 게임 메타데이터, 메인메뉴 BGM 정지 콜백(config.label_callbacks, `ending_letter` 예외), 트랜지션, text_cps, 빌드 설정
    ├── gui.rpy                      # 다크 차콜·앰버 골드 톤 GUI 설정 (Pretendard-Medium.otf, 본문 #f1f3f5, 버튼 #e9ecef, 호버/선택 #ffd43b, 비활성 #868e96, 플로팅 대사창 240px·yalign 0.96)
    ├── screens.rpy                  # Ren'Py 기본 스크린 + 다크 차콜/앰버 골드 전수 통일(`confirm`, `choice`, `nvl`, `notify`, `skip_indicator`, `file_slots`, `history`, `help`, `chapter_select`, `password_input_modal`, `game_menu`, `main_menu`, 플로팅 대사창, 캡슐 퀵메뉴, 2×2 카드형 환경설정)
    ├── fonts\
    │   ├── Pretendard-Medium.otf    # 본문/이름/선택지 대사 한글 폰트 (활성 적용)
    │   ├── MaruBuri-Bold.ttf        # 메인 타이틀·게임 메뉴 헤더 전용 명조 폰트
    │   └── MaruBuri-SemiBold.ttf    # 전체 UI/인터페이스(`gui.interface_text_font`) 공용 명조 폰트
    ├── SourceHanSansLite.ttf        # 기존 기본 폰트 (보존)
    ├── chapters\                    # 스토리 챕터 스크립트 (7개)
    │   ├── scene_opening.rpy        # 프롤로그 (강당 콜드 오픈)
    │   ├── scene_speech_common.rpy  # 오프닝/파이널 공용 연설 연출 레이블 (3개)
    │   ├── scene_chapter_01.rpy     # 1장: 삼육초와 중학교의 방황 (354줄)
    │   ├── scene_chapter_02.rpy     # 2장: 고교 진학, 멘헤라 연애, 나락 (719줄)
    │   ├── scene_chapter_03.rpy     # 3장: 전교회장 선거전 (425줄)
    │   ├── scene_final.rpy          # 마지막장: 전교회장 당선 및 엔딩 (192줄)
    │   └── scene_hidden_chapter.rpy # 히든 챕터: 잊을 수 없는 그 날의 기억 (220줄)
    ├── images\
    │   ├── end_letter.webp          # 엔딩 보너스 손편지 이미지 (1920x1080 .webp)
    │   ├── background\              # 배경 및 컷신성 이미지 (53개: 전원 1920x1080 .webp)
    │   └── character\               # 캐릭터 스탠딩 스프라이트 (20개: chunho 5, seojin 9, sister 6 / 전원 700x1000 RGBA .webp)
    ├── audio\                       # BGM 9개 + SFX 27개 (총 36개: 전원 .ogg)
    ├── gui\                         # GUI 이미지 리소스 (`main_menu.png` 1920x1080, `overlay/main_menu.png` 672x1080, `textbox.png` 1640x230, `namebox.png` 80x40, 다크 차콜·앰버 골드 `button/choice_*`·`button/slot_*`·`slider/horizontal_*`)
    ├── cache\ / saves\ / tl\ / libs\ # 엔진 런타임·세이브·번역·라이브러리 폴더
```

### 리소스 요약

| 구분 | 경로 | 파일 수 | 비고 |
| --- | --- | ---: | --- |
| 스크립트 | `game/*.rpy`, `game/chapters/*.rpy` | 12 | 코어 5 + 챕터 7 |
| 배경 이미지 | `game/images/background/` | 53 | `bg ` 접두사, 전원 `1920x1080 .webp` 통일 |
| 보너스/CG 이미지 | `game/images/` | 1 | `end_letter.webp` (`1920x1080 .webp`, `ending_letter` 전용) |
| 캐릭터 스프라이트 | `game/images/character/` | 20 | `chunho` 5종, `seojin` 9종, `sister` 6종 (전원 `700x1000 RGBA .webp`) |
| 오디오 | `game/audio/` | 36 | BGM 9 + SFX 27 (전원 `.ogg` 통일, 활성 35 + 미사용 1) |

---

## 2. 챕터 / 레이블(label) 흐름도

선형 스토리 진행(`script.rpy` → `call` 체인)과 `screens.rpy`의 `chapter_select` 스크린(단독 챕터 시작) 및 `persistent.clear` 기반 히든 챕터 해금 구조로 이루어져 있습니다.

```mermaid
flowchart TD
    Title["타이틀 화면 (screen main_menu)"] -->|"시작하기: Start()"| Start["label start (script.rpy)"]
    Title -->|"챕터 선택: ShowMenu('chapter_select')"| ChSelect["screen chapter_select (screens.rpy)"]
    Title -->|"persistent.ending_cleared == False: 🔒 ??? (비활성)"| Title
    Title -->|"persistent.ending_cleared == True: 🔓 대성이의 편지"| PwModal["screen password_input_modal (261224)"]
    PwModal -->|"일치: persistent.letter_unlocked = True"| EndingLetter["label ending_letter (script.rpy: end_letter + 대성 멘트 + 전역 축하)"]
    Title -->|"if persistent.letter_unlocked: 바로 실행"| EndingLetter
    EndingLetter -->|return| Title

    Start -->|call| Opening["label scene_opening"]
    Opening -->|call| Common1["speech_announce → speech_stage → speech_doubt"]
    Opening --> Ch1["label scene_chapter_01 (1장)"]
    Ch1 --> Ch2["label scene_chapter_02 (2장)"]
    Ch2 -->|"jump bad_end_02 (BAD END 02)"| EndTitle
    Ch2 --> Ch3["label scene_chapter_03 (3장)"]
    Ch3 --> Final["label scene_final (마지막장)"]

    Final -->|call| Common2["speech_announce → speech_doubt → speech_stage"]
    Final -->|"jump bad_end_01 (BAD END 01)"| EndTitle
    Final -->|"NORMAL END (찌질함은 영원하다)"| EndTitle
    Final --> ClearFlag["$ persistent.clear = True"]
    ClearFlag -->|"선택: 히든챕터 플레이"| Hidden["label scene_hidden_chapter"]
    ClearFlag -->|"선택: 타이틀로 돌아간다 (ending_cleared + 비밀번호 안내)"| EndTitle["타이틀 복귀"]
    Hidden -->|"ending_cleared + 비밀번호 안내 → return"| EndTitle

    ChSelect -->|"[Stop('music', fadeout=1.0), Start('scene_chapter_01~03 / scene_final')]"| DirectPlay["해당 챕터 단독 실행 후 return → 타이틀"]
    ChSelect -->|"if persistent.clear"| Hidden
```

### 레이블 상세 목록

| 레이블명 | 정의 위치 | 호출 위치 | 역할 |
| --- | --- | --- | --- |
| `start` | `script.rpy:5` | 메인 메뉴 `Start()` | 전체 선형 스토리 순차 `call` 라우터 |
| `ending_letter` | `script.rpy:27` | `screens.rpy:310,1741` (`Start`) | 손편지(`images/end_letter.webp`) 전체화면 감상 + `"대성"` 마무리 멘트 + 전역 축하 문구 후 타이틀 복귀 |
| `scene_opening` | `chapters/scene_opening.rpy:1` | `script.rpy:11` | 프롤로그 (강당 연설 콜드 오픈 및 내면 독백) |
| `speech_announce` | `chapters/scene_speech_common.rpy:6` | `scene_opening.rpy:5`, `scene_final.rpy:12` | 사회자 호명 및 강당 함성 공통 연출 |
| `speech_stage` | `chapters/scene_speech_common.rpy:15` | `scene_opening.rpy:6`, `scene_final.rpy:14` | 단상 등단 및 발걸음 연출 (`last_line` 인자 지원) |
| `speech_doubt` | `chapters/scene_speech_common.rpy:27` | `scene_opening.rpy:11` | 암전 정적 및 내면 독백 공통 연출 |
| `scene_chapter_01` | `chapters/scene_chapter_01.rpy:1` | `script.rpy:14`, `screens.rpy:1694` | 1장: 삼육초, 가출, 자전거 절도, 소년재판, 보호관찰소 |
| `scene_chapter_02` | `chapters/scene_chapter_02.rpy:1` | `script.rpy:17`, `screens.rpy:1701` | 2장: 성수고 입학, 차서진 연애, 4.9등급, 환승이별·각성 |
| `scene_chapter_03` | `chapters/scene_chapter_03.rpy:1` | `script.rpy:20`, `screens.rpy:1708` | 3장: 학종·학생회 1등 합격, 전교회장 자퇴빵, 3학년 유세 |
| `scene_final` | `chapters/scene_final.rpy:1` | `script.rpy:23`, `screens.rpy:1715` | 마지막장: 공약발표, 개표 승리, 뒤풀이, 현재 회고 및 `persistent.clear`·`persistent.ending_cleared` 해금 |
| `scene_hidden_chapter` | `chapters/scene_hidden_chapter.rpy:1` | `scene_final.rpy:206`, `screens.rpy:1724` | 히든 챕터: 고1 여름방학 에피소드 (`persistent.clear` 해금 대상, 종료 시 `persistent.ending_cleared` 설정) |
| `bad_end_01` | `chapters/scene_final.rpy:216` | `scene_final.rpy:30` (`jump`) | BAD END 01: 전교생 앞 이불킥 엔딩 (강당 연설 돌발 자폭 → 타이틀 복귀) |
| `bad_end_02` | `chapters/scene_chapter_02.rpy:729` | `scene_chapter_02.rpy:672` (`jump`) | BAD END 02: PC방 밤샘과 재수 엔딩 (배신 직후 도피 → 타이틀 복귀) |

> **참고:** `chapter_select`에서 `Start("scene_chapter_01")` 등으로 챕터를 직접 시작할 경우, 해당 레이블이 `return`으로 끝나므로 다음 챕터로 이어지지 않고 타이틀로 복귀합니다. 또한 `scene_opening`은 `speech_announce → speech_stage → speech_doubt` 순으로, `scene_final`은 `speech_announce → speech_doubt → speech_stage` 순으로 호출합니다. `bad_end_02`는 본편 `call` 체인 중 3장으로 넘어가지 않도록 `$ renpy.full_restart()`로 타이틀에 복귀하며, `scene_final`의 `bad_end_01`과 `NORMAL END`는 `return`으로 타이틀에 복귀합니다(히든 챕터 `persistent.clear` 해금은 진엔딩 루트 유지).

---

## 3. 캐릭터, NVL 스타일 및 변수 목록

### 3.1 정의된 캐릭터 (`game/definition.rpy`)

| 변수명 | 표시 이름 | 색상 / 속성 | 대사 수 | 비고 |
| --- | --- | --- | ---: | --- |
| `sys` | `None` (나레이션) | `italic=True` | 483 | 시스템·지문·독백 공용 |
| `nvl_sys` | `None` (NVL) | `kind=nvl` | 3 | 2장 스터디카페 포스트잇 독백 전용 |
| `me` | `병연` | `#ffd43b` (앰버 골드) | 104 | 주인공 (김병연) |
| `ch` | `천호` | `#74c0fc` (스카이 블루) | 16 | 절친 (맹천호), 스탠딩 보유 |
| `sj` | `차서진` | `#ffa8a8` (코랄 로즈) | 34 | 전 여자친구, 스탠딩 보유 |
| `ok` | `옥현` | 기본 화자색 (`#ffd43b`) | 3 | 3장 학생회 회장 경쟁 후보 |
| `yh` | `용화` | 기본 화자색 (`#ffd43b`) | 3 | 3장 부회장 경쟁 후보 (절친) |
| `st` | `승태` | 기본 화자색 (`#ffd43b`) | 5 | 3장·파이널 핵심 조력자 |
| `t_park` | `선생님 박` | 기본 화자색 (`#ffd43b`) | 3 | 3장 국제부·출마 권유 교사 |
| `jh` | `준호` | 기본 화자색 (`#ffd43b`) | 4 | 1장 자전거 절도 주도 친구 |
| `cop` | `이 순경` | 기본 화자색 (`#ffd43b`) | 11 | 1장 춘천경찰서 담당 경찰 |
| `judge` | `판사` | 기본 화자색 (`#ffd43b`) | 5 | 1장 소년재판정 판사 |
| `lim_teacher` | `임 선생` | 기본 화자색 (`#ffd43b`) | 2 | 1장 보호관찰소 강사 |
| `bad_kid_1` | `교육생 A` | 기본 화자색 (`#ffd43b`) | 4 | 1장 보호관찰소 교육생 |
| `bad_kid_2` | `교육생 B` | 기본 화자색 (`#ffd43b`) | 1 | 1장 보호관찰소 교육생 |
| `pe_head` | `체육부장` | 기본 화자색 (`#ffd43b`) | 2 | 2장 학생회 체육부장 선배 |
| `teacher_council` | `학생회 담당 교사` | 기본 화자색 (`#ffd43b`) | 5 | 3장 학생회 서류 반려/면접 교사 |
| `sister` | `첫째누나` | `#d0bfff` (라벤더 퍼플) | 15 | 히든 챕터(`scene_hidden_chapter.rpy`), 스탠딩 보유 |

### 3.2 전역 오디오 콜백 (`game/definition.rpy`, `game/options.rpy`)

- `renpy.music.register_channel("type_sfx", mixer="sfx", loop=True)` (`definition.rpy`)
- `play_typing_sound` (`definition.rpy`): `config.all_character_callbacks`에 등록되어 모든 캐릭터(NVL 포함) 대사 출력 시 `audio/keyboard.ogg` 재생, 출력 종료(`slow_done`, `end`) 시 `fadeout=0.1` 정지.
- `stop_main_menu_bgm` (`options.rpy`): `config.label_callbacks`에 등록되어 메인메뉴 관련 레이블(`_` 접두사, `"main_menu"` 포함, `main_menu` 전역 변수 활성 상태) 및 손편지 보너스 엔딩(`"ending_letter"`)을 제외한 어떤 레이블로 진입하든 `config.main_menu_music`이 재생 중이면 `fadeout=1.0`으로 페이드아웃 정지. (`screens.rpy` `chapter_select` 버튼의 `Stop("music", fadeout=1.0)`과 함께 이중 안전장치 구성)

### 3.3 NVL 스타일 현황

- `screens.rpy`의 `nvl_window` 배경(PC 및 `small` 변형)을 밝은 기본 이미지(`gui/nvl.png`)에서 다크 반투명 배경(`Solid("#0d0f17e6")`)으로 교체했으며, `nvl_button_text` 대비 색상(`#e9ecef` / `#ffd43b` / `#868e96`)을 명시했습니다.
- 실제 사용처는 `chapters/scene_chapter_02.rpy:677-687` (`nvl_sys` 3줄 + `nvl clear`) 한 곳입니다.

### 3.4 변수 목록 (`default` / `persistent` / 주요 `define`)

| 종류 | 변수명 | 선언 위치 | 초기값 | 사용 현황 |
| --- | --- | --- | --- | --- |
| `default` | `bike_choice` | `definition.rpy:51` | `""` | `scene_chapter_01.rpy:178,183,190` (1장 분기 1회 사용 후 미참조) |
| `default` (`persistent`) | `persistent.clear` | `definition.rpy:52` | `False` | `scene_final.rpy:200`에서 `True` 설정, `screens.rpy:1718`에서 히든 챕터 버튼 해금 조건으로 참조 |
| `default` (`persistent`) | `persistent.ending_cleared` | `definition.rpy:53` | `False` | `scene_final.rpy:209`, `scene_hidden_chapter.rpy:215`에서 `True` 설정, `screens.rpy:309`에서 메인메뉴 `🔒 ???` → `🔓 대성이의 편지` 해금 조건으로 참조 |
| `default` (`persistent`) | `persistent.letter_unlocked` | `definition.rpy:54` | `False` | `screens.rpy:310,1739`에서 비밀번호(`261224`) 해제 완료 여부 저장 및 `Start("ending_letter")` 직행 조건으로 참조 |
| `default` | `preferences.text_cps` | `options.rpy:200` | `35` | 기본 텍스트 출력 속도 (중복 선언 정리 완료) |
| `default` | `preferences.afm_time` | `options.rpy:119` | `15` | 기본 자동 넘김 지연 시간 |
| `define` | `config.name` / `build.name` | `options.rpy:14, 38` | `"BHK_lifestory"` | 게임 타이틀 및 빌드명 |
| `define` | `config.version` | `options.rpy:25` | `"1.0"` | 게임 버전 |
| `define` | `config.save_directory` | `options.rpy:142` | `"BHK_lifestory-1794362783"` | 세이브 경로 |
| `define` | `gui.*_font` | `gui.rpy:62,65,68` | 본문·이름 `Pretendard-Medium.otf` / UI `MaruBuri-SemiBold.ttf` | 대사 가독성(고딕)과 메뉴·설정 감성(명조) 이원화 |
| `define` | `gui.text_size` / `gui.text_line_spacing` | `gui.rpy:71,72` | `34` / `8` | 대사 글자 크기 및 줄 간격 (`screens.rpy` `say_dialogue`에 바인딩) |
| `define` | `gui.text_color` / `gui.accent_color` | `gui.rpy:55,28` | `'#f1f3f5'` / `'#ffd43b'` | 다크 차콜·앰버 골드 톤 기본 텍스트·화자/강조 색상 (`idle '#e9ecef'`, `hover/selected '#ffd43b'`, `insensitive '#868e96'`) |
| `define` | `gui.textbox_*` / `gui.name_*` / `gui.dialogue_*` | `gui.rpy:102~138` | `height 240`, `yalign 0.96`, `name (180,-28)`, `dialogue (220,58,w1480)` | 1640×230 플로팅 카드 대사창·경계선 위 이름표·중앙 균형 대사 정렬 |
| `define` | `gui.quick_button_text_*` | `gui.rpy:191~195` | `idle '#adb5bd'` / `hover '#ffd43b'` | 대사창 하단 여백에 배치되는 퀵 메뉴 가시성·색상 설정 |
| `transform` | `bounce` / `shiver` | `definition.rpy:55,59` | `yoffset -18` / `xoffset ±8` | 캐릭터 등장·감정 격화 모션 (6곳 시범 적용) |
| `define` | `flash` / `red_flash` | `definition.rpy:67,68` | `Fade(..., "#ffffff" / "#c0392b")` | 클라이맥스 섬광 전환 효과 (2장 택시·폰·포스트잇 구간 적용) |

---

## 4. 에셋 호출 현황 및 누락 / 미사용 목록

### 4.1 배경 (`bg `) 현황

- **보유 파일:** 53개 (`game/images/background/`, 전원 `1920x1080 .webp` 규격 통일)
- **정상 매칭 사용:** **53개 전부 사용** (미사용 배경 **0개**, 누락된 배경 호출 **0종**)

### 4.2 이벤트 컷신 (`cg_`) 현황

- 현재 `game/images/` 내 `cg_` 접두사를 가진 파일은 **0개**입니다.
- 실제 컷신 성격의 이미지(`bg court_summon.webp`, `bg police_call.webp`, `bg park_sunset 02.webp`, `bg alley_wait_02.webp`, `bg bed_phone_01.webp`, `bg bed_phone_02.webp`, `bg study_cafe_desk_01~03.webp` 등)는 모두 `images/background/`에 `bg ` 접두사(`1920x1080 .webp`)로 저장·호출되고 있습니다.

### 4.3 캐릭터 스탠딩 스프라이트 현황

- **보유 파일 (20개, 전원 `700x1000 RGBA .webp`):**
  - `chunho`: `normal`(4회), `serious`(6회), `angry`(2회), `sad`(1회), `happy`(3회) — **전부 사용** (`.webp`)
  - `seojin`: `happy`(4회), `normal`(1회), `sad`(0회), `shy`(1회), `angry`(1회), `outside`(1회), `hidden_1`(1회), `hidden_2`(1회), `hidden_3`(2회) (전원 `.webp`)
  - `sister`: `surprised_1`(1회), `surprised_2`(1회), `shy`(1회), `sigh`(1회), `angry`(1회), `normal`(1회) — **전부 사용** (`scene_hidden_chapter.rpy`, 전원 `.webp`)
- **미사용 스프라이트 (1개):** `game/images/character/seojin outside.webp`
- **누락된 스프라이트 호출 (1종):** `pe_senior` (`scene_chapter_02.rpy:296` `show pe_senior`, `303` `hide pe_senior`)

### 4.4 오디오 현황

- **보유 파일 (36개 — 전원 `.ogg` 통일, 활성 35개 / 미사용 1개):**
  - BGM (9개): `bgm awakening.ogg`, `bgm_daily.ogg`, `bgm_dark.ogg`, `bgm_main_menu.ogg`, `bgm_mystery.ogg`, `bgm_pcbang.ogg`, `bgm_sad.ogg`, `bgm_suspense_daily.ogg`, `bisang.ogg`
  - SFX/Ambience (27개): `boom.ogg`, `boom_low.ogg`, `clock_ticking.ogg`, `crowded.ogg`, `door_slam_close.ogg`, `door_slam_open.ogg`, `doorlock_open.ogg`, `footsteps_stage.ogg`, `gavel_bang.ogg`, `keyboard.ogg`(전역 콜백), `phone_dial.ogg`, `phone_pickup.ogg`, `phone_ring.ogg`, `sfx_applause_cheer.ogg`, `sfx_bass_drop.ogg`, `sfx_car_door.ogg`, `sfx_click.ogg`, `sfx_finger_snap.ogg`(미사용), `sfx_footsteps_stairs.ogg`, `sfx_grab.ogg`, `sfx_heartbeat.ogg`, `sfx_idea.ogg`, `sfx_katalk.ogg`, `sfx_paper_flutter.ogg`, `sfx_pen_scratch.ogg`, `sfx_phone_beep.ogg`, `sliding_door.ogg`
- **활성 오디오 누락:** **0종**
- **주석 처리된 미구현 오디오 호출:** 총 **20종 / 33곳** (`bgm_school_life.ogg`, `bgm_troubled_romance.ogg`, `bgm_suspense_daily.ogg`, `bgm_victory_rise.ogg`, `sfx_car_brake.ogg`, `sfx_pen_slam.ogg` 등 챕터 1~히든 전반에 산재).

---

## 5. 포니테일 법칙 기준 정리 대상 목록

### 완료된 항목 (1차 정리 반영)
- [x] **누락 활성 오디오 4종(7곳) 임시 주석 처리:** `bgm_school_life.ogg`, `bgm_troubled_romance.ogg`, `bgm_suspense_daily.ogg`, `bgm_victory_rise.ogg`
- [x] **BGM 채널 오기 수정:** `scene_chapter_02.rpy`의 `play sound "audio/bgm_sad.ogg"` → `play music`
- [x] **배경 파일명 불일치 8종 매칭:** `bg waiting_01`, `bg study_cafe_desk_01`, `bg room_night`, `bg auditorium`, `bg highschool_hallway`, `bg izakaya`로 스크립트 호출부 통일 (미사용 배경 0개)
- [x] **오타 및 들여쓰기 수정:** `scene_final.rpy` 거절 선택지(`"타이틀로 돌아간다"`), 줄바꿈 들여쓰기 공백 제거, 인명 오타(`김병연`, `맹천호`) 수정
- [x] **중복 코드 정리:** `options.rpy`의 `default preferences.text_cps` 중복 제거(35만 유지), `scene_chapter_02.rpy` 연속 중복 `stop music` 및 선행 줌인 없는 `camera:` 리셋 제거
- [x] **잔재 주석 정리:** 튜토리얼성 `menu:` 주석, `.png` 안내 주석, 프롬프트 병합 잔재 주석 정리
- [x] **타이틀 화면 1920x1080·웜 다크 톤 정비:** `gui/main_menu.png` 1920x1080 리사이징, `gui/overlay/main_menu.png` 좌측 35%(672x1080) 다크 그라데이션 교체, `gui.rpy` 앰버/골드·오프화이트 색상 통일(`#f59f00`, `#dee2e6`, `#ffd43b`), `screens.rpy` `main_menu` 배경 `size (1920, 1080)` 정렬 및 타이틀/버전 좌측 상단 배치
- [x] **다크 게임 메뉴 오버레이 및 가시성 강화:** `screens.rpy` `game_menu`에서 밝은 `gui/overlay/game_menu.png` 제거 후 다크 반투명 배경(`Solid("#11131ce6")`) 적용, `navigation_button_text`/`radio_button_text`/`check_button_text` 대비 색상 명시, `gui.rpy` 텍스트 색상 정비(`accent '#f59f00'`, `idle '#e9ecef'`, `hover/selected '#ffd43b'`, `insensitive '#868e96'`)
- [x] **플로팅 카드형 대사창·이름표·퀵 메뉴 리뉴얼:** `gui/textbox.png`(1640×230, `#11131cd9` + 얇은 테두리) 및 `gui/namebox.png`(80×40) 생성·적용, `gui.rpy` 대사창(`height 240`, `yalign 0.96`)·이름표(`xpos 180`, `ypos -28`)·대사(`xpos 220`, `ypos 58`, `width 1480`)·퀵 메뉴(`idle '#adb5bd'`, `hover '#ffd43b'`) 정비, `definition.rpy` 개별 화자 색상 제거로 `gui.accent_color` (`#ffd43b`) 통일
- [x] **전수 UI 다크 차콜(`#141722`)·앰버 골드(`#f59f00`/`#ffd43b`) 통일:**
  - `confirm` (`Solid("#000000b3")` 가림막 + `Solid("#141722f5")` 프레임), `frame` (`Solid("#141722f5")`), `nvl` (`Solid("#0d0f17e6")`, 모바일 포함), `notify` / `skip_indicator` (`Solid("#141722e6")`)의 흰색 기본 배경 제거
  - `choice`·`file_slots` 버튼 리소스 4종(`gui/button/choice_*`, `slot_*`)을 다크 차콜(`#141722e6`) 및 호버 앰버 골드 테두리(`#ffd43b`) 이미지로 교체 및 스타일 바인딩
  - `history`, `help`, `file_slots`, `chapter_select` 포함 전체 UI 텍스트 대비 일괄 정비(본문 `#f1f3f5`, 일반 버튼 `#e9ecef`, 호버/선택 `#ffd43b`, 비활성 `#868e96`)
- [x] **메인메뉴 BGM 자동 페이드아웃 처리:** 기존 `definition.rpy`의 `config.start_callbacks`를 제거하고, `options.rpy`에 `config.label_callbacks`(`stop_main_menu_bgm`)를 등록해 메인메뉴 외 어떤 챕터 레이블로 진입하든 `config.main_menu_music`을 `fadeout=1.0`으로 정지 (`screens.rpy` `chapter_select`의 `[Stop("music", fadeout=1.0), Start("scene_*")]`와 병행, 중복 `stop music` 제거 유지)
- [x] **선택지 4종 및 즉사형 배드/노멀 엔딩 추가 (새 파일 미생성, 정사 대사 보존):**
  - 선택지 1 (`scene_chapter_03.rpy:38`): 국제부 초대 부장 호언장담 직후 태도 분기 (천호 팩폭 4줄 티키타카 후 정사 합류)
  - 선택지 2 (`scene_final.rpy:26` → `label bad_end_01` at `:218`): 강당 연설 직전 마이크 자폭 분기 (`[BAD END 01. 전교생 앞 이불킥 엔딩]`)
  - 선택지 3 (`scene_chapter_02.rpy:665` → `label bad_end_02` at `:729`): 스터디카페 포스트잇 각성 직전 도피 분기 (`[BAD END 02. PC방 밤샘과 재수 엔딩]`, `bg pc_bang` 활용)
  - 선택지 4 (`scene_final.rpy:176`): 결말 정리 직전 마지막 한마디 분기 (진엔딩 및 `persistent.clear` 해금 유지 vs `[NORMAL END. 찌질함은 영원하다]`)
- [x] **텍스트 에필로그 폐지 및 손편지 잠금/비밀번호/보너스 엔딩 시스템 구현 (새 파일 미생성):**
  - 기존 `chapters/scene_final.rpy`의 NVL 텍스트 에필로그(`label ending_letter`) 전면 제거, 진엔딩(`scene_final.rpy:209`) 및 히든엔딩(`scene_hidden_chapter.rpy:215`) 종료 시 `persistent.ending_cleared = True` 설정 및 비밀번호(`261224`) 안내 `centered` 출력
  - `definition.rpy`에 `persistent.ending_cleared`·`persistent.letter_unlocked` 추가, `screens.rpy` `navigation`(`if main_menu:`)에 잠금 비활성 버튼(`🔒 ???`) / 해금 버튼(`🔓 대성이의 편지`) 및 비밀번호 검증 모달 `screen password_input_modal` 구현
  - `script.rpy:27`에 `label ending_letter` 리뉴얼(`config.main_menu_music` `if_changed` 유지 + `options.rpy` `stop_main_menu_bgm` 예외 처리, `images/end_letter.webp` 전체화면 감상, `"대성"` 마무리 멘트 3줄, 최종 전역 축하 문구 출력 후 타이틀 복귀)
  - `game/images/end_letter.jpg`(`2752x1536`)을 `game/images/end_letter.webp`(`1920x1080 .webp`)로 변환·원본 정리 및 `script.rpy` 경로 동기화 완료

- [x] **리소스 규격 일괄 통일 및 코드 경로 호환성 정비:**
  - `game/images/background/` 비규격 19종(`.jpg` 18, `.png` 1)을 `1920x1080 .webp`로 일괄 변환·원본 정리 (총 45종 규격 통일)
  - `game/audio/` `.mp3` 7종을 `.ogg`로 일괄 변환·원본 정리 (총 18종 `.ogg` 통일)
  - `game/images/character/seojin outside.jpg` 외곽 flood-fill 투명화 후 `700x1000 RGBA .webp` 변환·원본 삭제
  - `options.rpy`, `screens.rpy`, `scene_chapter_02.rpy`, `scene_final.rpy`, `scene_hidden_chapter.rpy` 내 오디오 경로 8곳 `.ogg` 전환 (`scene_final.rpy:150` 누락 경로 수정 포함)
- [x] **신규 SFX 10종 일괄 `.ogg` 변환 및 스크립트 적용:**
  - `game/audio/` 신규 `.mp3` 10종(`clock_ticking`, `gavel_bang`, `phone_dial`, `sfx_applause_cheer`, `sfx_car_door`, `sfx_footsteps_stairs`, `sfx_grab`, `sfx_katalk`, `sfx_pen_scratch`, `sfx_phone_beep`)을 `.ogg`로 변환·원본 정리 (총 28종 `.ogg` 통일, 미사용 0개)
  - 5개 챕터(`scene_chapter_01~03.rpy`, `scene_final.rpy`, `scene_hidden_chapter.rpy`) 주석 처리 호출 13곳(신규 11곳 + 기존 보유 `phone_ring.ogg`/`sfx_heartbeat.ogg` 2곳) 활성화 및 루프/장시간 효과음(`clock_ticking.ogg`, `sfx_pen_scratch.ogg`) 정지 구문 반영
- [x] **배경 이미지 교체분 19종 `1920x1080 .webp` 일괄 변환 및 동기화:**
  - `game/images/background/` 교체 `.jpeg` 19종(`2720x1530`)을 `1920x1080 .webp`로 일괄 변환·원본 삭제 (총 45종 전원 `1920x1080 .webp` 통일)
  - `scene_chapter_02.rpy`의 `bg park_sunset 01`/`02` 호출과 파일명 100% 매칭 검증 완료 (누락 0개, 미사용 0개)
- [x] **신규 캐릭터 스프라이트 `sister surprised_1, 2` 규격 통일 및 스케일 보정:**
  - `game/images/character/sister surprised_1.png`, `sister surprised_2.png`(`1752x2336 RGBA`)을 비율 유지 크롭으로 `700x1000 RGBA .webp` 변환·원본 `.png` 삭제 및 `surprised_2` 인물 비율·위치 보정
- [x] **히든 챕터 신규 배경(`bg bedroom_1, 2`)·캐릭터(`sister normal, shy`) 규격 통일:**
  - `bg bedroom_1.jpeg`, `bg bedroom_2.jpeg`(`2720x1530`)을 `1920x1080 .webp`로 변환·원본 삭제 (배경 총 46종 전원 `1920x1080 .webp` 통일)
  - `sister normal.png`, `sister shy.png`(`1696x2422 RGBA`)을 `700x1000 RGBA .webp`로 변환·원본 삭제 (캐릭터 총 15종 전원 `700x1000 RGBA .webp` 통일)
- [x] **신규 캐릭터 스프라이트 5종 규격 통일 및 `sister` 캐릭터 정의·치환:**
  - `seojin hidden_1~3.png`, `sister angry.png`, `sister sigh.png`(`1696x2422 RGBA`)을 `700x1000 RGBA .webp`로 변환·원본 `.png` 삭제 (캐릭터 총 20종 전원 `700x1000 RGBA .webp` 통일)
  - `definition.rpy`에 `define sister = Character("첫째누나")` 추가 및 `scene_hidden_chapter.rpy`의 `"첫째 누나"` 문자열 화자 15건을 `sister`로 일괄 치환
- [x] **신규 배경 6종 `1920x1080 .webp` 변환 및 오디오 6종 `.ogg` 통일·코드 반영:**
  - `game/images/background/` 신규 `.jpeg` 6종(`bg bedroom_1`, `bg bulletin board`, `bg council_poster`, `bg strategy_night`, `bg third_grade_classroom`, `bg writing_paper`)을 비율 유지 중앙 크롭으로 `1920x1080 .webp` 변환·원본 삭제 (배경 총 51종 전원 `1920x1080 .webp` 통일, 누락·미사용 0개)
  - `game/audio/` 신규 `.mp3` 6종(`bgm awakening`, `bgm_suspense_daily`, `sfx_bass_drop`, `sfx_finger_snap`, `sfx_idea`, `sliding_door`)을 `.ogg`(Vorbis)로 변환·원본 삭제 (오디오 총 34종 전원 `.ogg` 통일)
  - `game/chapters/scene_chapter_03.rpy`의 `.mp3` 호출 경로 6곳(`bgm_suspense_daily.ogg`, `bgm awakening.ogg` 2곳, `sfx_bass_drop.ogg`, `sfx_idea.ogg`, `sliding_door.ogg`)을 `.ogg`로 반영 완료
- [x] **퀵메뉴 캡슐 바(안 A) 및 2×2 다크 카드형 환경설정(안 1) 리뉴얼:**
  - `game/gui/slider/horizontal_*.png` 4종을 슬림 다크 트랙(`#2b3040`)·앰버 게이지(`#f59f00`)·원형 골드 핸들(`#ffd43b`) 이미지로 교체하고 `screens.rpy` `style slider`에 `left_bar`/`right_bar`·`thumb_offset 12` 적용
  - `screens.rpy` `screen quick_menu`를 대사창 우측 하단 일체형 다크 캡슐 바(`Frame("gui/namebox.png", 16, 10)`, 구분점 `·`, 간결한 라벨 8종)로 개편하고 `gui.rpy` 퀵 버튼 크기/여백 정비
  - `screens.rpy` `screen preferences`를 2×2 다크 카드 그리드(`화면 모드`, `넘기기`, `텍스트 & 진행`, `사운드`) + 앰버 골드 테두리 필 토글 버튼(`pref_toggle_button`) + 580px 슬림 골드 슬라이더 구조로 개편
- [x] **메인화면 배경 이미지 교체 (`main_menu.jpeg` → `1920x1080 main_menu.png`):**
  - `game/gui/main_menu.jpeg`(`2688x1512`)을 `1920x1080 PNG`(`game/gui/main_menu.png`)로 변환·원본 삭제 및 메인화면 리소스(`main_menu.png`, `overlay/main_menu.png`, `bgm_main_menu.ogg`) 무결성 확인
- [x] **메인 타이틀·서브타이틀 및 마루 부리 폰트 적용:**
  - `options.rpy` `config.name`을 `"그날의 교실 오늘의 한잔"`으로 변경
  - `screens.rpy` `screen main_menu`에 가로 1줄 타이틀(`그날의 교실 오늘의 한잔`, `MaruBuri-Bold.ttf` 50px `#ffd43b`), 앰버 포인트 라인, 서브타이틀+버전 가로 배치(`BHY Lifestory v1.0`, `MaruBuri-SemiBold.ttf`) 적용
  - `gui.rpy` `gui.interface_text_font`를 `MaruBuri-SemiBold.ttf`로 전환해 불러오기·환경설정·조작방법 등 전체 UI 폰트를 마루 부리로 통일(`game_menu_label_text`는 `MaruBuri-Bold.ttf`), `screen navigation`에서 `버전정보` 버튼 제거
- [x] **소챕터 `save_name` 기점 15곳 추가 및 역전재판 스타일 세로 6칸 세이브/로드 UI 개편:**
  - `scene_opening`, `scene_chapter_01~03`, `scene_final`, `scene_hidden_chapter` 주요 기점 15곳에 `$ save_name = "..."` 추가 (저장 시 현재 소챕터명 자동 기록)
  - `gui.rpy`(`file_slot_cols = 1`, `file_slot_rows = 6`) 및 `screens.rpy` `screen file_slots`를 썸네일 없는 세로 6칸 직사각형 리스트(`01`~`06` 번호·소챕터명·일시·개별 삭제 버튼 `×` + `일반/자동/퀵` 탭)로 개편
- [x] **배경 교체(`bg auditorium`) `1920x1080 .webp` 및 신규 효과음(`sfx_paper_flutter`) `.ogg` 변환·코드 반영:**
  - `game/images/background/bg auditorium.jpeg`(`2304x1728`)을 비율 유지 중앙 크롭으로 `1920x1080 .webp` 변환·교체 후 원본 `.jpeg` 삭제 (배경 총 51종 전원 `1920x1080 .webp` 유지)
  - `game/audio/sfx_paper_flutter.mp3`를 `.ogg`(Vorbis)로 변환·원본 삭제 (오디오 총 35종 전원 `.ogg` 통일)
  - `game/chapters/scene_final.rpy:72`의 호출 경로를 `audio/sfx_paper_flutter.ogg`로 수정 완료
- [x] **배경 22종 및 `end_letter` `1920x1080 .webp` 일괄 변환·정리:**
  - `game/images/background/` `.jpeg` 22종(`2688x1512`)과 `game/images/end_letter.jpeg`(`2688x1512`)을 `1920x1080 .webp`로 일괄 변환하고 원본 `.jpeg` 삭제 (배경 총 53종 및 `end_letter.webp` 전원 `1920x1080 .webp` 통일, 누락·미사용 0개)
- [x] **Ren'Py `lint` 텍스트 태그 크래시 수정 및 오디오 포맷 정상화:**
  - `game/chapters/scene_chapter_02.rpy:364, 371`의 `{cps=10}` 미닫힘 태그에 `{/cps}` 추가하여 런타임 예외 해소
  - `game/audio/boom.ogg`, `game/audio/boom_low.ogg`(MP3 헤더 혼입)를 정식 Ogg Vorbis(`OggS`)로 재인코딩 완료 (오디오 총 36종 전원 정상 `.ogg` 통일)
- [x] **배경 교체분 7종 `1920x1080 .webp` 일괄 변환·정리:**
  - `game/images/background/` `.jpeg` 7종(`bg bicycle`, `bg courtroom`, `bg dark_house`, `bg lecture_room`, `bg middle_school_classroom`, `bg room_night`, `bg street_night`, `2688x1512`)을 `1920x1080 .webp`로 일괄 변환하고 원본 `.jpeg` 삭제 (배경 총 53종 전원 `1920x1080 .webp` 통일, 누락·미사용 0개)
- [x] **플레이 동선 및 UX 4종 개선:**
  - `screens.rpy` `chapter_select`에 단독 재생 안내 문구 및 `PROLOGUE : 강당 단상 위`(`Start("scene_opening")`) 버튼 추가
  - `screens.rpy` `password_input_modal`에 전역일 힌트(`힌트: 전역일 6자리 (YYMMDD)`) 추가
  - `script.rpy` `ending_letter` 손편지 감상 구간에 `renpy.notify` 클릭 안내 추가
  - `scene_final.rpy`(`NORMAL END`, `BAD END 01`) 및 `scene_chapter_02.rpy`(`BAD END 02`)에 진엔딩·보너스 메뉴 유도 안내 문구 추가
- [x] **주요 인물 4인 화자 이름 색상 구분:**
  - `definition.rpy`에 다크 차콜 대사창 대비를 맞춘 화자 색상 적용 (`병연` `#ffd43b`, `천호` `#74c0fc`, `차서진` `#ffa8a8`, `첫째누나` `#d0bfff`; 기타 조연은 기본 `#ffd43b` 유지)
- [x] **영화 스타일 엔딩 크레딧 스크롤 추가:**
  - `scene_final.rpy`에 `credits_scroll` Transform 및 `ending_credits_roll` Text 이미지(타이틀·CAST·STAFF·SPECIAL THANKS·전역 축하)를 추가해 진엔딩 직후 14초 스크롤 재생(클릭 스킵 지원) 후 `THE END`·히든 챕터 해금으로 연결
- [x] **`chapter_select` 버튼 스타일 중복 축소:**
  - `screens.rpy`에 `chapter_select_button` / `chapter_select_button_text` 스타일과 `style_prefix "chapter_select"`를 적용해 7개 버튼의 반복 속성 정리
- [x] **배드/노멀 엔딩 직후 선택지 즉시 복귀 기능 추가:**
  - `scene_chapter_02.rpy`(`bad_end_02` → `bad_end_02_choice`) 및 `scene_final.rpy`(`bad_end_01` → `bad_end_01_choice`, `NORMAL END` → `normal_end_choice`)에 `"다시 선택지로 돌아가시겠습니까?"` 선택 메뉴를 추가해 배경 복원 후 직전 선택지부터 재시작 또는 타이틀 복귀 지원
- [x] **세이브 `퀵` 탭 및 게임 하단 `Q.저장`/`Q.로드` 버튼 제거:**
  - `screens.rpy` `file_slots`에서 `퀵` 탭 제거(`일반` / `자동`만 유지) 및 `quick_menu`에서 `Q.저장`·`Q.로드` 제거

### 잔여 선택 정리 대상 (미승인 / 추후 에셋 추가 시)
1. **미제작 에셋 1종:** 캐릭터 스프라이트 `pe_senior` (`scene_chapter_02.rpy:296, 303`) — 에셋 추가 또는 텍스트 연출로 대체 필요.
2. **미사용 스프라이트 2개:** `game/images/character/seojin angry.webp`, `game/images/character/seojin outside.webp` (보존 중).
3. **소소한 코드 일관성:** `scene_chapter_01.rpy:75`(`hide chunho normal`), `scene_chapter_02.rpy:437,446`(동일 배경 중복 전환), `$renpy.pause(...)` 공백 스타일.
4. **주석 처리된 미구현 오디오 33곳:** 추후 사운드 제작 계획에 따라 활성화 또는 일괄 정리 검토.
