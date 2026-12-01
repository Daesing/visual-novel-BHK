# AGENTS.md — Ren'Py Visual Novel Project Rules

## 1. 핵심 개발 원칙: 포니테일 법칙 (Ponytail Rule / YAGNI)
- **오버엔지니어링 금지:** 현재 요청된 기능과 연출을 구현하는 데 필요한 최소한의 코드만 작성한다.
- **선형 구조 유지:** 사용자가 명시적으로 분기/호감도/미니게임 시스템을 요청하지 않는 한, 임의로 복잡한 상태 머신, 커스텀 스크린, 매니저 클래스, 불필요한 추상화 계층을 만들지 않는다.
- **4단계 최소화 사다리:**
  1. Ren'Py 기본 문법(`scene`, `show`, `with`, `menu`, `jump`, `call`, `persistent`)으로 해결 가능한가? → 기본 문법만 사용한다.
  2. 기존 `.rpy` 파일(예: `script.rpy`, `definitions.rpy`, `options.rpy`) 수정으로 해결되는가? → 새 파일을 만들지 않는다.
  3. 리소스 경로/Transform 조정이 필요한가? → 이미지 선언부만 간결하게 수정한다.
  4. Python 블록(`init python` / `$`)이 꼭 필요한가? → 단 1~5줄 이내의 최소 로직만 허용한다.
- **기존 자산 보존:** 이미 작성된 대사 텍스트, 캐릭터 정의, `persistent` 해금 조건, 파일명 규칙(`bg `, `cg_`, `캐릭터명 표정`)을 임의로 변경하거나 삭제하지 않는다.

## 2. 프로젝트 아키텍처 & 에셋 컨벤션
- **구현 구조:** 선형적 스토리 진행 + 엔딩 클리어 후 `persistent.clear` 기반 히든 챕터 해금 구조.
- **이미지 네이밍 규칙 (`game/images/`):**
  - 배경: `bg <장소명>` (예: `bg auditorium_podium`, `bg modern_izakaya`, `bg bedroom`, `bg counting_room`)
  - 이벤트 CG: `cg_<장면명>_<번호>` (예: `cg_alley_wait_01`, `cg_bed_phone_01`)
  - 캐릭터 스탠딩: `<캐릭터영문명> <표정>` (예: `seojin normal`, `chunho normal`)
- **문서화 규칙:** 코드 수정이나 구조 리팩토링 후에는 반드시 `docs/ARCHITECTURE.md`를 최신 상태로 동기화한다.

## 3. 작업 및 응답 규칙
- 파일을 수정하기 전에 변경 대상 파일과 수정 이유를 3줄 이내로 먼저 요약한다.
- 한국어로 간결하게 답변한다.