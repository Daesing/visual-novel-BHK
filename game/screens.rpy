################################################################################
## 초기화
################################################################################

init offset = -1


################################################################################
## 스타일
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize 24
    right_bar Frame("gui/slider/horizontal_idle_bar.png", 6, 0, tile=False)
    left_bar Frame("gui/slider/horizontal_hover_bar.png", 6, 0, tile=False)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"
    thumb_offset 12

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Solid("#141722f5")



################################################################################
## 게임내 스크린
################################################################################


## Say 스크린 #####################################################################
##
## Say 스크린은 플레이어에게 대사를 출력할 때 씁니다. 화자 who와 대사 what, 두
## 개의 매개변수를 받습니다. (화자 이름이 없으면 who는 None일 수 있음)
##
## 이 스크린은 id "what"을 가진 텍스트 디스플레이어블을 생성해야 합니다. (이 디
## 스플레이어블은 렌파이의 대사 출력에 필요합니다.) id "who" 와 id "window" 디스
## 플레이블이 존재할 경우 관련 스타일 속성이 적용됩니다.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"


    ## 사이드 이미지가 있는 경우 글자 위에 표시합니다. 휴대폰 환경에서는 보이지
    ## 않습니다.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Character 객체를 통해 스타일을 지정할 수 있도록 namebox를 사용할 수 있게 만듭
## 니다.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=0.5)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    line_spacing gui.text_line_spacing
    adjust_spacing False

## Input 스크린 ###################################################################
##
## 플레이어 입력을 받는 renpy.input을 출력할 때 쓰이는 스크린입니다. prompt 매개
## 변수를 통해 입력 지문을 표시할 수 있습니다.
##
## 이 스크린은 id "input"을 가진 input 디스플레이어블을 생성해야 합니다.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice 스크린 ##################################################################
##
## menu 명령어로 생성된 게임내 선택지를 출력하는 스크린입니다. 한 개의 매개변수
## items를 받고, 이는 선택지 내용(caption)과 선택지 결과(action)이 있는 오브젝트
## 가 들어있는 리스트입니다.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")
    idle_background Frame("gui/button/choice_idle_background.png", gui.choice_button_borders, tile=gui.choice_button_tile)
    hover_background Frame("gui/button/choice_hover_background.png", gui.choice_button_borders, tile=gui.choice_button_tile)

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    idle_color "#e9ecef"
    hover_color "#ffd43b"
    selected_color "#ffd43b"
    insensitive_color "#868e96"


## Quick Menu 스크린 ##############################################################
##
## 퀵메뉴는 게임 외 메뉴 접근성을 높여주기 위해 게임 내에 표시됩니다.

screen quick_menu():

    ## 다른 화면 위에 표시되는지 확인합니다.
    zorder 100

    if quick_menu:

        frame:
            style "quick_menu_frame"

            hbox:
                style_prefix "quick"
                style "quick_menu"

                textbutton _("되감기") action Rollback()
                text "·" style "quick_sep"
                textbutton _("대사록") action ShowMenu('history')
                text "·" style "quick_sep"
                textbutton _("자동") action Preference("auto-forward", "toggle")
                text "·" style "quick_sep"
                textbutton _("스킵") action Skip() alternate Skip(fast=True, confirm=True)
                text "·" style "quick_sep"
                textbutton _("저장") action ShowMenu('save')
                text "·" style "quick_sep"
                textbutton _("Q.저장") action QuickSave()
                text "·" style "quick_sep"
                textbutton _("Q.로드") action QuickLoad()
                text "·" style "quick_sep"
                textbutton _("설정") action ShowMenu('preferences')


## 플레이어가 UI(스크린)을 일부러 숨기지 않는 한 퀵메뉴가 게임 내에 오버레이로
## 출력되게 합니다.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_menu_frame is empty
style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text
style quick_sep is text

style quick_menu_frame:
    background Frame("gui/namebox.png", 16, 10)
    xalign 0.915
    yalign 0.985
    xpadding 16
    ypadding 4

style quick_menu:
    spacing 2
    yalign 0.5

style quick_sep:
    size 17
    color "#495057"
    yalign 0.5

style quick_button:
    properties gui.button_properties("quick_button")
    yalign 0.5

style quick_button_text:
    properties gui.text_properties("quick_button")
    selected_idle_color "#ffd43b"
    selected_hover_color "#fff3bf"


################################################################################
## Main과 Game Menu 스크린
################################################################################

## Navigation 스크린 ##############################################################
##
## 이 스크린은 메인메뉴와 게임외 메뉴에 포함되어 다른 메뉴로 이동하거나 게임을
## 시작/종료할 수 있게 합니다.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("시작하기") action Start()
            textbutton _("챕터 선택") action ShowMenu("chapter_select")

            if persistent.ending_cleared:
                textbutton _("🔓 개발자의 편지") action (Start("ending_letter") if persistent.letter_unlocked else Show("password_input_modal"))
            else:
                textbutton _("🔒 ???") action None

        else:

            textbutton _("대사록") action ShowMenu("history")

            textbutton _("저장하기") action ShowMenu("save")

        textbutton _("불러오기") action ShowMenu("load")

        textbutton _("환경설정") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("리플레이 끝내기") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("메인 메뉴") action MainMenu()

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## 도움말 메뉴는 모바일 디바이스와 맞지 않아 불필요합니다.
            textbutton _("조작방법") action ShowMenu("help")

        if renpy.variant("pc"):

            ## iOS에서는 종료 버튼이 금지되어 있으며 Android 및 웹에서는 불필요
            ## 합니다.
            textbutton _("종료하기") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")
    activate_sound "audio/sfx_click.ogg"

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color


## Main Menu 스크린 ###############################################################
##
## 렌파이가 시작할 때 메인메뉴를 출력합니다.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## 이렇게 하면 다른 메뉴 화면이 모두 교체됩니다.
    tag menu

    add gui.main_menu_background:
        size (1920, 1080)

    ## 이 빈 프레임은 좌측 35% 영역에 어두운 그라데이션 오버레이를 적용합니다.
    frame:
        style "main_menu_frame"

    ## use 명령어로 스크린 내에 다른 스크린을 불러옵니다. 메인 메뉴 스크린의 내
    ## 용물은 navigation 스크린에 있습니다.
    use navigation

    if gui.show_name:

        vbox:
            style "main_menu_vbox"

            text _("나의 과거이야기"):
                style "main_menu_title"

            null height 8
            add Solid("#f59f00") xsize 64 ysize 2
            null height 6

            hbox:
                spacing 12

                text "BHY Lifestory":
                    style "main_menu_subtitle"
                    yalign 1.0

                text "v[config.version]":
                    style "main_menu_version"
                    yalign 0.9


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_subtitle is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 672
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xpos gui.navigation_xpos
    xanchor 0.0
    ypos 105
    yanchor 0.0
    xmaximum 900
    spacing 4

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)
    xalign 0.0

style main_menu_title:
    properties gui.text_properties("title")
    font "fonts/MaruBuri-Bold.ttf"
    size 50
    color "#ffd43b"
    outlines [(2, "#0d0f17cc", 0, 2)]

style main_menu_subtitle:
    font "fonts/MaruBuri-SemiBold.ttf"
    size 24
    color "#dee2e6"
    kerning 1.5
    outlines [(1, "#0d0f17cc", 0, 1)]

style main_menu_version:
    properties gui.text_properties("version")
    font "fonts/MaruBuri-SemiBold.ttf"
    size 18
    color "#868e96"


## Game Menu 스크린 ###############################################################
##
## 게임 메뉴의 기본 틀입니다. 매개변수 title로 스크린 제목을 정하고, 배경, 제목,
## 그리고 navigation 스크린을 출력합니다.
##
## scroll 매개변수는, None, "viewport" 혹은 "vpgrid" 중 하나여야 합니다.
## transclude 명령어를 통해 다른 스크린을 이 스크린 내부에 불러옵니다.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background:
            size (1920, 1080)
    else:
        add gui.game_menu_background

    add Solid("#11131ce6")

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## 탐색 섹션을 위한 공간 예약.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("돌아가기"):
        style "return_button"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    font "fonts/MaruBuri-Bold.ttf"
    size 75
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## About 스크린 ###################################################################
##
## 이 스크린은 게임과 렌파이 엔진 크레딧과 저작권 정보를 표시합니다.
##
## 특별할 것이 없으므로 스크린을 새로 커스터마이징하여 만드는 예제이기도 합니다.

screen about():

    tag menu

    ## 이 use 명령어로 game_menu 스크린을 이 스크린 내에 불러옵니다. use 명령어
    ## 하위블럭(vbox 내용)은 game_menu 스크린 내 transclude 명령어가 있는 곳에
    ## 다시 불려집니다.
    use game_menu(_("버전정보"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("버전 [config.version!t]\n")

            ## gui.about 의 내용은 보통 options.rpy에 있습니다.
            if gui.about:
                text "[gui.about!t]\n"

            text _("{a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only] 으로 만들어진 게임.\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## Load 그리고 Save 스크린 ###########################################################
##
## 이 스크린은 세이브/로드에 쓰입니다. 거의 동일하기 때문에, file_slots 스크린을
## 불러와서 씁니다.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("저장하기"))


screen load():

    tag menu

    use file_slots(_("불러오기"))


screen file_slots(title):

    use game_menu(title):

        vbox:
            spacing 28
            xalign 0.5
            yalign 0.45

            ## 세로 6칸 역전재판 스타일 직사각형 슬롯 리스트
            vbox:
                spacing 14
                xalign 0.5

                for i in range(6):

                    $ slot = i + 1
                    $ has_save = FileLoadable(slot)
                    $ slot_title = FileSaveName(slot) or _("저장된 기록")

                    hbox:
                        spacing 12
                        xalign 0.5

                        button:
                            style "slot_bar_button"
                            action FileAction(slot)

                            fixed:
                                xfill True
                                yfill True

                                hbox:
                                    xalign 0.0
                                    yalign 0.5
                                    spacing 24

                                    text "{:02d}".format(slot):
                                        style "slot_num_text"
                                        yalign 0.5

                                    add Solid("#2b3040") xsize 1 ysize 44 yalign 0.5

                                    if has_save:
                                        text slot_title:
                                            style "slot_chapter_text"
                                            yalign 0.5
                                    else:
                                        text _("— 빈 슬롯 —"):
                                            style "slot_empty_text"
                                            yalign 0.5

                                if has_save:
                                    text FileTime(slot, format=_("{#file_time}%Y.%m.%d  %H:%M"), empty=""):
                                        style "slot_time_bar_text"
                                        xalign 1.0
                                        yalign 0.5

                            key "save_delete" action FileDelete(slot)

                        if has_save:
                            textbutton "×":
                                style "slot_delete_button"
                                action FileDelete(slot)
                        else:
                            null width 56

            ## 일반 / 자동 / 퀵 전환 탭
            hbox:
                style_prefix "pref_toggle"
                xalign 0.5
                spacing 14

                textbutton _("일반") action FilePage(1)

                if config.has_autosave:
                    textbutton _("{#auto_page}자동") action FilePage("auto")

                if config.has_quicksave:
                    textbutton _("{#quick_page}퀵") action FilePage("quick")


style slot_bar_button is button
style slot_num_text is gui_text
style slot_chapter_text is gui_text
style slot_empty_text is gui_text
style slot_time_bar_text is gui_text
style slot_delete_button is button
style slot_delete_button_text is button_text

style slot_bar_button:
    xsize 1180
    ysize 92
    xpadding 32
    ypadding 14
    idle_background Frame("gui/button/choice_idle_background.png", 12, 12)
    hover_background Frame("gui/button/choice_hover_background.png", 12, 12)
    selected_idle_background Frame("gui/button/choice_hover_background.png", 12, 12)
    selected_hover_background Frame("gui/button/choice_hover_background.png", 12, 12)
    activate_sound "audio/sfx_click.ogg"

style slot_num_text:
    font "fonts/MaruBuri-Bold.ttf"
    size 28
    color "#ffd43b"
    min_width 44

style slot_chapter_text:
    size 27
    idle_color "#f1f3f5"
    hover_color "#ffd43b"

style slot_empty_text:
    size 25
    idle_color "#6c757d"
    hover_color "#adb5bd"

style slot_time_bar_text:
    size 21
    color "#adb5bd"

style slot_delete_button:
    xsize 56
    ysize 92
    idle_background Frame("gui/button/choice_idle_background.png", 12, 12)
    hover_background Frame("gui/button/choice_hover_background.png", 12, 12)

style slot_delete_button_text:
    size 28
    xalign 0.5
    yalign 0.5
    idle_color "#868e96"
    hover_color "#ff6b6b"

style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    color "#f1f3f5"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.text_properties("page_button")
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color

style slot_button:
    properties gui.button_properties("slot_button")
    idle_background Frame("gui/button/slot_idle_background.png", gui.slot_button_borders, tile=gui.button_tile)
    hover_background Frame("gui/button/slot_hover_background.png", gui.slot_button_borders, tile=gui.button_tile)

style slot_button_text:
    properties gui.text_properties("slot_button")
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color


## Preferences 스크린 #############################################################
##
## Preferences 스크린에서는 각종 환경설정을 플레이어가 지정할 수 있습니다.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("환경설정"), scroll="viewport"):

        vbox:
            spacing 28

            ## 상단 2카드: 화면 모드 / 넘기기
            hbox:
                spacing 28

                if renpy.variant("pc") or renpy.variant("web"):

                    frame:
                        style "pref_card"
                        yminimum 205

                        vbox:
                            spacing 18

                            label _("화면 모드") style "pref_card_label"
                            add Solid("#2b3040") xsize 596 ysize 1

                            hbox:
                                style_prefix "pref_toggle"
                                spacing 14

                                textbutton _("창 화면") action Preference("display", "window")
                                textbutton _("전체 화면") action Preference("display", "fullscreen")

                frame:
                    style "pref_card"
                    yminimum 205

                    vbox:
                        spacing 18

                        label _("넘기기") style "pref_card_label"
                        add Solid("#2b3040") xsize 596 ysize 1

                        hbox:
                            style_prefix "pref_toggle"
                            spacing 12
                            box_wrap True

                            textbutton _("읽지 않은 지문") action Preference("skip", "toggle")
                            textbutton _("선택지 이후") action Preference("after choices", "toggle")
                            textbutton _("화면 전환 효과") action InvertSelected(Preference("transitions", "toggle"))

            ## 하단 2카드: 텍스트 & 진행 / 사운드
            hbox:
                style_prefix "slider"
                spacing 28

                frame:
                    style "pref_card"
                    yminimum 320

                    vbox:
                        spacing 16

                        label _("텍스트 & 진행") style "pref_card_label"
                        add Solid("#2b3040") xsize 596 ysize 1

                        vbox:
                            spacing 10
                            label _("텍스트 속도") style "pref_item_label"
                            bar value Preference("text speed")

                        null height 8

                        vbox:
                            spacing 10
                            label _("자동 진행 시간") style "pref_item_label"
                            bar value Preference("auto-forward time")

                frame:
                    style "pref_card"
                    yminimum 320

                    vbox:
                        spacing 16

                        label _("사운드") style "pref_card_label"
                        add Solid("#2b3040") xsize 596 ysize 1

                        if config.has_music:
                            vbox:
                                spacing 10
                                label _("배경음 음량") style "pref_item_label"
                                bar value Preference("music volume")

                        if config.has_sound:
                            vbox:
                                spacing 10
                                label _("효과음 음량") style "pref_item_label"
                                hbox:
                                    spacing 12
                                    bar value Preference("sound volume")
                                    if config.sample_sound:
                                        textbutton _("테스트") action Play("sound", config.sample_sound) style "pref_toggle_button"

                        if config.has_voice:
                            vbox:
                                spacing 10
                                label _("음성 음량") style "pref_item_label"
                                hbox:
                                    spacing 12
                                    bar value Preference("voice volume")
                                    if config.sample_voice:
                                        textbutton _("테스트") action Play("voice", config.sample_voice) style "pref_toggle_button"

                        if config.has_music or config.has_sound or config.has_voice:
                            null height 6
                            textbutton _("모두 음소거"):
                                action Preference("all mute", "toggle")
                                style "pref_toggle_button"


style pref_card is frame
style pref_card_label is gui_label
style pref_card_label_text is gui_label_text
style pref_item_label is gui_label
style pref_item_label_text is gui_label_text
style pref_toggle_button is button
style pref_toggle_button_text is button_text

style pref_card:
    background Frame("gui/namebox.png", 16, 16)
    xsize 660
    xpadding 32
    ypadding 26

style pref_card_label:
    top_margin 0
    bottom_margin 0

style pref_card_label_text:
    size 28
    color "#ffd43b"
    bold True

style pref_item_label:
    top_margin 4
    bottom_margin 0

style pref_item_label_text:
    size 22
    color "#e9ecef"

style pref_toggle_button:
    idle_background Frame("gui/button/choice_idle_background.png", 12, 12)
    hover_background Frame("gui/button/choice_hover_background.png", 12, 12)
    selected_idle_background Frame("gui/button/choice_hover_background.png", 12, 12)
    selected_hover_background Frame("gui/button/choice_hover_background.png", 12, 12)
    xpadding 22
    ypadding 10

style pref_toggle_button_text:
    size 22
    idle_color "#adb5bd"
    hover_color "#ffd43b"
    selected_idle_color "#ffd43b"
    selected_hover_color "#fff3bf"
    insensitive_color gui.insensitive_color

style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color

style slider_slider:
    xsize 580

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 675


## History 스크린 #################################################################
##
## 지난 대사록을 출력합니다. _history_list 에 저장된 대사 기록을 확인합니다.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## 이 스크린은 내용이 아주 많을 수 있으므로 prediction을 끕니다.
    predict False

    use game_menu(_("대사록"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:

                ## history_height 이 None일 경우 레이아웃이 틀어지지 않게 합니
                ## 다.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## 화자 Character에 화자 색깔이 지정되어 있으면 불러옵니
                        ## 다.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("대사가 없습니다.")


## 이것은 대사록 화면에 표시할 수 있는 태그를 결정합니다.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")
    color "#f1f3f5"

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Help 스크린 ####################################################################
##
## 입력장치의 기능을 설명합니다. 각 입력장치별 설정은 keyboard_help, mouse_help,
## gamepad_help 스크린을 각각 불러와서 출력합니다.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("조작방법"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("키보드") action SetScreenVariable("device", "keyboard")
                textbutton _("마우스") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("게임패드") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("엔터(Enter)")
        text _("대사 진행 및 UI (선택지 포함) 선택.")

    hbox:
        label _("스페이스(Space)")
        text _("대사를 진행하되 선택지는 선택하지 않음.")

    hbox:
        label _("화살표 키")
        text _("UI 이동.")

    hbox:
        label _("이스케이프(Esc)")
        text _("게임 메뉴 불러옴.")

    hbox:
        label _("컨트롤(Ctrl)")
        text _("누르고 있는 동안 대사를 스킵.")

    hbox:
        label _("탭(Tab)")
        text _("대사 스킵 토글.")

    hbox:
        label _("페이지 업(Page Up)")
        text _("이전 대사로 롤백.")

    hbox:
        label _("페이지 다운(Page Down)")
        text _("이후 대사로 롤포워드.")

    hbox:
        label "H"
        text _("UI를 숨김.")

    hbox:
        label "S"
        text _("스크린샷 저장.")

    hbox:
        label "V"
        text _("{a=https://www.renpy.org/l/voicing}대사 읽어주기 기능{/a} 토글.")

    hbox:
        label "Shift+A"
        text _("접근성 메뉴를 엽니다.")


screen mouse_help():

    hbox:
        label _("클릭")
        text _("대사 진행 및 UI (선택지 포함) 선택.")

    hbox:
        label _("가운데 버튼이나 휠버튼 클릭")
        text _("UI를 숨김.")

    hbox:
        label _("우클릭")
        text _("게임 메뉴 불러옴.")

    hbox:
        label _("휠 위로")
        text _("이전 대사로 롤백.")

    hbox:
        label _("휠 아래로")
        text _("이후 대사로 롤포워드.")


screen gamepad_help():

    hbox:
        label _("오른쪽 트리거(RT)\nA버튼/아래 버튼")
        text _("대사 진행 및 UI (선택지 포함) 선택.")

    hbox:
        label _("왼쪽 트리거\n왼쪽 어깨")
        text _("이전 대사로 롤백.")

    hbox:
        label _("오른쪽 범퍼(RB)")
        text _("이후 대사로 롤포워드.")

    hbox:
        label _("D-Pad, 아날로그 스틱")
        text _("UI 이동.")

    hbox:
        label _("Start, Guide, B/Right Button")
        text _("게임 메뉴 불러옴.")

    hbox:
        label _("Y버튼/위 버튼")
        text _("UI를 숨김.")

    textbutton _("조정") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.text_properties("help_button")
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0

style help_text:
    color "#f1f3f5"



################################################################################
## 그 외 스크린
################################################################################


## Confirm 스크린 #################################################################
##
## 게임 입력 관련 예/아니오 질문을 플레이어에게 할 때 이 스크린을 표시합니다.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## 이 스크린이 출력 중일 때 다른 스크린과 상호작용할 수 없게 합니다.
    modal True

    zorder 200

    style_prefix "confirm"

    add Solid("#000000b3")

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("네") action yes_action
                textbutton _("아니오") action no_action

    ## 우클릭과 esc는 '아니오'를 입력하는 것과 같습니다.
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Solid("#141722f5")
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"
    color "#f1f3f5"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color


## Skip indicator 스크린 ##########################################################
##
## Skip_indicator 스크린은 스킵 중일 때 "스킵 중"을 표시하기 위해 출력됩니다.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("넘기는 중")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## 이 transform으로 화살표를 순서대로 페이드인/페이드아웃합니다.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Solid("#141722e6")
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size
    color "#f1f3f5"

style skip_triangle:
    ## BLACK RIGHT-POINTING SMALL TRIANGLE 글리프가 있는 글꼴을 사용해야 합니다.
    font "DejaVuSans.ttf"
    color "#ffd43b"


## Notify 스크린 ##################################################################
##
## Notify 스크린으로 플레이어에게 메시지를 출력합니다. (예를 들어 '퀵세이브 완
## 료'나 '스크린샷 저장 완료')
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Solid("#141722e6")
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")
    color "#f1f3f5"


## NVL 스크린 #####################################################################
##
## NVL모드 대사와 선택지를 출력합니다.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## vpgrid나 vbox 내에 대사를 출력합니다.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## 주어진 경우 메뉴를 표시합니다. config.narrator_menu가 True로 설정된
        ## 경우 메뉴가 잘못 표시될 수 있습니다.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## 동시에 출력될 수 있는 NVL 대사의 최대치를 조정합니다.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background Solid("#0d0f17e6")
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color


## Bubble screen ###############################################################
##
## 말풍선 화면은 말풍선을 사용할 때 플레이어에게 대화를 표시하는 데 사용됩니다.
## 말풍선 화면은 말풍선 화면과 동일한 매개변수를 사용하며, "what" 아이디로 표시
## 가능 항목을 생성해야 하며, "namebox", "who", "window" 아이디로 표시 가능 항목
## 을 생성할 수 있습니다.
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## 모바일 버전
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## 마우스가 없고 화면이 작을 가능성이 높으므로, 퀵메뉴 버튼의 크기를 키우고 가짓
## 수를 줄입니다.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style "quick_menu"
            style_prefix "quick"

            textbutton _("되감기") action Rollback()
            textbutton _("넘기기") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("자동진행") action Preference("auto-forward", "toggle")
            textbutton _("메뉴") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background Solid("#0d0f17e6")

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background None

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 1305

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900

screen chapter_select():
    tag menu

    # 배경 어둡게 덮기 (또는 메인 배경 이미지 지정 가능)
    add Solid("#141722")

    vbox:
        align (0.5, 0.5)
        spacing 25

        text "CHAPTER SELECT" size 52 color "#f59f00" xalign 0.5 bold True
        text "선택한 챕터만 단독 재생되며, 종료 시 타이틀로 돌아갑니다." size 22 color "#adb5bd" xalign 0.5

        null height 15

        # 각 버튼 클릭 시 메인메뉴 BGM을 페이드아웃하고 해당 챕터의 label로 즉시 게임 시작
        textbutton "PROLOGUE : 강당 단상 위":
            xalign 0.5
            text_size 32
            text_idle_color "#e9ecef"
            text_hover_color "#ffd43b"
            action [Stop("music", fadeout=1.0), Start("scene_opening")]

        textbutton "CHAPTER 01 : 철없던 시절과 소년재판소":
            xalign 0.5
            text_size 32
            text_idle_color "#e9ecef"
            text_hover_color "#ffd43b"
            action [Stop("music", fadeout=1.0), Start("scene_chapter_01")]

        textbutton "CHAPTER 02 : 성수고 입학과 지독한 첫사랑":
            xalign 0.5
            text_size 32
            text_idle_color "#e9ecef"
            text_hover_color "#ffd43b"
            action [Stop("music", fadeout=1.0), Start("scene_chapter_02")]

        textbutton "CHAPTER 03 : 전설의 성수고 전교회장 자퇴빵":
            xalign 0.5
            text_size 32
            text_idle_color "#e9ecef"
            text_hover_color "#ffd43b"
            action [Stop("music", fadeout=1.0), Start("scene_chapter_03")]

        textbutton "CHAPTER FINAL : 전교회장 당선 및 엔딩":
            xalign 0.5
            text_size 32
            text_idle_color "#e9ecef"
            text_hover_color "#ffd43b"
            action [Stop("music", fadeout=1.0), Start("scene_final")]

        # 엔딩 클리어(persistent.clear) 시 히든 챕터 해금
        if persistent.clear:
            textbutton "CHAPTER HIDDEN : 잊을 수 없는 그 날의 기억":
                xalign 0.5
                text_size 32
                text_idle_color "#e9ecef"
                text_hover_color "#ffd43b"
                action [Stop("music", fadeout=1.0), Start("scene_hidden_chapter")]

        null height 30

        textbutton "뒤로 가기":
            xalign 0.5
            text_size 26
            text_idle_color "#e9ecef"
            text_hover_color "#ffd43b"
            action Return()


init python:
    def _check_letter_pw(pw):
        if pw == "261224":
            persistent.letter_unlocked = True
            renpy.save_persistent()
            renpy.run([Hide("password_input_modal"), Start("ending_letter")])
        else:
            sc = renpy.get_screen("password_input_modal")
            if sc:
                sc.scope["pw_error"] = True
            renpy.restart_interaction()

    class _LetterPwInput(ScreenVariableInputValue):
        def enter(self):
            _check_letter_pw(self.get_text())


screen password_input_modal():
    modal True
    zorder 200

    default pw_input = ""
    default pw_error = False

    add Solid("#000000b3")

    frame:
        background Solid("#141722f5")
        padding (60, 50)
        align (0.5, 0.5)
        xsize 680

        vbox:
            xalign 0.5
            spacing 28

            text "비밀번호를 입력하세요." size 34 color "#ffd43b" bold True xalign 0.5
            text "힌트: 전역일 6자리 (YYMMDD)" size 22 color "#adb5bd" xalign 0.5

            frame:
                background Solid("#0d0f17")
                xsize 360
                ysize 72
                xalign 0.5
                padding (20, 12)

                input:
                    id "pw"
                    value _LetterPwInput("pw_input", default=True, returnable=False)
                    allow "0123456789"
                    length 6
                    color "#ffd43b"
                    size 38
                    xalign 0.5
                    yalign 0.5

            if pw_error:
                text "비밀번호가 일치하지 않습니다." size 24 color "#ff6b6b" xalign 0.5

            hbox:
                xalign 0.5
                spacing 90

                textbutton _("확인"):
                    text_size 28
                    text_idle_color "#e9ecef"
                    text_hover_color "#ffd43b"
                    action Function(_check_letter_pw, pw_input)

                textbutton _("취소"):
                    text_size 28
                    text_idle_color "#adb5bd"
                    text_hover_color "#ffd43b"
                    action Hide("password_input_modal")

    key "game_menu" action Hide("password_input_modal")