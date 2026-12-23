![나의 과거이야기 타이틀](./title.JPG)

# 나의 과거이야기 (`BHY_lifestory`)

Ren'Py 엔진으로 제작된 선형 스토리 기반 비주얼 노벨 프로젝트입니다.

---

## 주요 특징

- **선형 스토리 + 해금형 보너스 구조:** 프롤로그부터 마지막장까지의 본편 전개와 분기 엔딩(진엔딩 / 노멀 엔딩 / 배드 엔딩 2종), 클리어 후 해금되는 히든 챕터 및 보너스 손편지 엔딩을 지원합니다.
- **커스텀 다크 UI:** 다크 차콜(`#141722`)과 앰버 골드(`#f59f00` / `#ffd43b`) 톤으로 통일된 타이틀, 플로팅 카드형 대사창, 캡슐형 퀵메뉴, 2×2 카드형 환경설정, 소챕터명이 기록되는 세로 6칸 세이브/로드 화면을 제공합니다.
- **챕터 선택 기능:** 타이틀 메뉴의 `챕터 선택`에서 각 챕터를 단독으로 다시 플레이할 수 있습니다.
- **에셋 규격 통일:**
  - 배경 / 보너스 이미지: `1920×1080 .webp`
  - 캐릭터 스탠딩: `700×1000 RGBA .webp`
  - 오디오(BGM / SFX): `.ogg`

---

## 챕터 구성

| 챕터 | 파일 | 개요 |
| --- | --- | --- |
| 프롤로그 | `game/chapters/scene_opening.rpy` | 강당 연설 콜드 오픈 |
| 1장 | `game/chapters/scene_chapter_01.rpy` | 초·중학교 시절과 방황 |
| 2장 | `game/chapters/scene_chapter_02.rpy` | 고교 진학, 연애와 좌절, 각성 |
| 3장 | `game/chapters/scene_chapter_03.rpy` | 학생회 도전과 전교회장 선거전 |
| 마지막장 | `game/chapters/scene_final.rpy` | 공약 발표, 개표, 그리고 엔딩 |
| 히든 챕터 | `game/chapters/scene_hidden_chapter.rpy` | 진엔딩 클리어 후 해금되는 보너스 에피소드 |

---

## 실행 방법

1. [Ren'Py SDK](https://www.renpy.org/)를 설치하고 실행합니다.
2. Ren'Py 런처의 **환경설정 → 프로젝트 디렉토리**에서 이 저장소의 상위 폴더를 지정하거나 프로젝트를 불러옵니다.
3. 프로젝트 목록에서 `visual-novel-BHK`를 선택하고 **프로젝트 실행(Launch Project)** 을 클릭합니다.

---

## 프로젝트 구조

```text
visual-novel-BHK/
├── README.md                  # 프로젝트 개요 및 실행 안내
├── title.JPG                  # README 상단 타이틀 배너 이미지
├── AGENTS.md                  # 개발 규칙 (포니테일 법칙 / 에셋 컨벤션)
├── docs/
│   └── ARCHITECTURE.md        # 상세 아키텍처, 레이블 흐름도, 에셋 현황
└── game/
    ├── script.rpy             # 메인 진입점(label start), 챕터 라우터, 보너스 엔딩
    ├── definition.rpy         # 캐릭터, 전역 변수, 타건음 콜백, 공용 연출
    ├── options.rpy            # 게임 메타데이터, 오디오 콜백, 빌드 설정
    ├── gui.rpy                # 폰트·색상·대사창 등 GUI 수치 설정
    ├── screens.rpy            # 타이틀, 챕터 선택, 세이브/로드, 환경설정 등 UI 스크린
    ├── chapters/              # 스토리 챕터 스크립트 (.rpy)
    ├── images/                # 배경(background/), 캐릭터(character/), 보너스 이미지
    ├── audio/                 # BGM 및 효과음 (.ogg)
    ├── fonts/                 # 한글 폰트 (Pretendard, MaruBuri)
    └── gui/                   # 커스텀 GUI 이미지 리소스
```

---

## 관련 문서

- [AGENTS.md](./AGENTS.md) — 프로젝트 개발 원칙 및 네이밍 규칙
- [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) — 상세 구조, 레이블 흐름도, 변수 및 에셋 전수 목록
