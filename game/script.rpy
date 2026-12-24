# ==============================================================================
# script.rpy : 메인 진입점 및 챕터 라우터
# ==============================================================================

label start:
    # 0. 초기 환경 세팅
    scene black with fade

    # 1. 오프닝
    call scene_opening from _call_scene_opening

    # 2. 1장: 삼육초와 중학교의 방황
    call scene_chapter_01 from _call_scene_chapter_01

    # 3. 2장: 고교 진학, 멘헤라 연애, 나락
    call scene_chapter_02 from _call_scene_chapter_02

    # 4. 3장: 전교회장 선거전
    call scene_chapter_03 from _call_scene_chapter_03

    # 5. 마지막장: 전교회장 당선 및 엔딩
    call scene_final from _call_scene_final

    return


label ending_letter:
    play music config.main_menu_music fadein 2.0 if_changed
    scene black with fade

    if renpy.loadable("images/end_letter.webp"):
        show end_letter with dissolve
    else:
        centered "{color=#ffd43b}game/images/end_letter.webp 파일을 찾을 수 없습니다.{/color}"

    window hide
    $ renpy.notify("편지를 다 읽으셨다면 화면을 클릭해 주세요.")
    $ renpy.pause()

    if renpy.loadable("images/end_letter.webp"):
        hide end_letter with dissolve

    window show
    "대성" "형 인생의 1막을 이렇게나마 담아봤는데 재밌게 하셨을지 모르겠네요."
    "대성" "이런 게임은 인생 처음 만들어봐서 조금 부족한 부분도 있었을 텐데, 플레이하는 동안 한 번이라도 피식하셨다면 그걸로 만족입니다."
    "대성" "실화 고증 살리느라 머리 좀 썼는데, 엔딩까지 다 보셨으니 이제 진짜 민간인 복귀 신고 완료네요."
    "대성" "내일이 바로 크리스마스인데 행복하고 따뜻한 연말 잘 보내시고, 곧 다가올 2027년 새해 복도 많이 받으세요!"
    "대성" "밖에서도 늘 꽃길만 걸으시고, 나중에 시간 맞으면 꼭 맛있는 거 먹으면서 또 봅시다."
    "대성" "PS. 나중에 결혼할 때 되면 한 번 불러주세요. 꼭 놀러 가겠습니다."

    centered "{b}{size=40}{color=#ffd43b}[[2026. 12. 24. 병장 김병연 만기 전역을 진심으로 축하합니다 - Fin.]{/color}{/size}{/b}"
    return
