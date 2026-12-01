# ==============================================================================
# definition.rpy : 등장인물 및 전역 상태 정의
# ==============================================================================

init python:
    # 텍스트 전용 오디오 채널 등록
    renpy.music.register_channel("type_sfx", mixer="sfx", loop=True)

    def play_typing_sound(event, interact=True, **kwargs):
        if not interact:
            return

        # 글자가 화면에 찍히기 시작할 때 -> 타건음 재생
        if event == "show":
            renpy.music.play("audio/keyboard.ogg", channel="type_sfx", loop=True)

        # 타이핑이 끝났거나 클릭으로 스킵했을 때 -> 즉시 정지
        elif event in ("slow_done", "end"):
            renpy.music.stop(channel="type_sfx", fadeout=0.1)

    # 모든 캐릭터(NVL 포함)에 타건음 콜백을 자동 적용
    config.all_character_callbacks.append(play_typing_sound)

    # 메인메뉴에서 본편([시작하기] / [챕터 선택]) 진입 시 메인메뉴 BGM 자동 페이드아웃
    def stop_main_menu_bgm():
        if config.main_menu_music and renpy.music.get_playing(channel="music") == config.main_menu_music:
            renpy.music.stop(channel="music", fadeout=1.0)

    config.start_callbacks.append(stop_main_menu_bgm)

# 시스템 및 독백
define sys = Character(None, italic=True)
define nvl_sys = Character(None, kind=nvl)

# 주요 인물
define me = Character("병연")
define ch = Character("천호")
define sj = Character("차서진")
define ok = Character("옥현")
define yh = Character("용화")
define st = Character("승태")
define t_park = Character("선생님 박")

# 챕터 1
define jh = Character("준호")      # 자전거 절도를 주도한 친구
define cop = Character("이 순경")  # 담당 경찰
define judge = Character("판사")
define lim_teacher = Character("임 선생")
define bad_kid_1 = Character("교육생 A")
define bad_kid_2 = Character("교육생 B")

# 챕터 2~3
define pe_head = Character("체육부장")             # 체육부장 선배
define teacher_council = Character("학생회 담당 교사")


# 전역 상태 변수
default bike_choice = ""  # 1장 자전거 사건 경찰 통화 응답 ("honest" / "lie")
default persistent.clear = False

# 공용 Transform (캐릭터 감정 모션)
transform bounce:
    easein 0.12 yoffset -18
    easeout 0.12 yoffset 0

transform shiver:
    linear 0.05 xoffset -8
    linear 0.05 xoffset 8
    linear 0.05 xoffset -5
    linear 0.05 xoffset 5
    linear 0.05 xoffset 0

# 공용 전환 효과 (섬광)
define flash = Fade(0.1, 0.0, 0.3, color="#ffffff")
define red_flash = Fade(0.1, 0.0, 0.4, color="#c0392b")
