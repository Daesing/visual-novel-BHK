label scene_opening:
    $ save_name = "프롤로그 · 강당 단상 위"
    # ---------------------------------------------------------
    # 1. COLD OPEN: 강당 선거 단상 (시끄럽고 혼란스러운 현장)
    # ---------------------------------------------------------
    call speech_announce from _call_speech_announce_1
    call speech_stage from _call_speech_stage_1

    # ---------------------------------------------------------
    # 2. 정적과 내면 독백
    # ---------------------------------------------------------
    call speech_doubt from _call_speech_doubt

    $ renpy.pause(0.8)

    sys "인생이 언제부터 꼬이기 시작했는지는 명확하지 않다."
    sys "다만 분명한 것은, 밑바닥을 찍고 나서야 비로소 눈이 뜨였다는 사실이다."
    sys "이제부터 시작하는 이야기는 지금의 내가 되기까지의 이야기다."

    stop music fadeout 1.0

    return
