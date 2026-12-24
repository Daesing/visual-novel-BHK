transform credits_scroll:
    xalign 0.5
    ypos 1.05
    yanchor 0.0
    linear 14.0 ypos -0.05 yanchor 1.0

image ending_credits_roll = Text(
    "{font=fonts/MaruBuri-Bold.ttf}{size=52}{color=#ffd43b}나의 과거이야기{/color}{/size}{/font}\n"
    "{size=26}{color=#adb5bd}성수고 피카레스크 : 김병연의 기록{/color}{/size}\n\n\n\n"
    "{size=24}{color=#f59f00}CAST{/color}{/size}\n\n"
    "주연  김병연\n\n"
    "맹천호  ·  차서진  ·  옥현\n"
    "용화  ·  승태  ·  선생님 박\n"
    "준호  ·  이 순경  ·  판사  ·  임 선생\n"
    "체육부장  ·  학생회 담당 교사  ·  첫째누나\n\n\n\n"
    "{size=24}{color=#f59f00}STAFF{/color}{/size}\n\n"
    "기획 · 각본 · 제작   이대성\n"
    "원작 실화 제공    김병연\n\n\n\n"
    "{size=24}{color=#f59f00}SPECIAL THANKS{/color}{/size}\n\n"
    "성수고등학교의 그 시절 모든 기억들\n"
    "그리고 이 이야기를 끝까지 함께해 준 당신에게\n\n\n\n"
    "{font=fonts/MaruBuri-Bold.ttf}{size=38}{color=#ffd43b}2026. 12. 24.{/color}{/size}{/font}\n"
    "{size=30}병장 김병연 만기 전역을 진심으로 축하합니다{/size}",
    text_align=0.5,
    font="fonts/MaruBuri-SemiBold.ttf",
    size=30,
    color="#f1f3f5",
    line_spacing=12,
)

label scene_final:
    $ save_name = "최종장 · 강당 공약발표회"

    sys "성수고등학교 강당. 전교생 수백 명의 시선이 단상 위로 쏠려 있다."
    sys "방금 전, 기호 1번 옥현의 공약 발표가 끝났다."
    sys "평소 반듯하고 모범생 이미지였던 옥현마저 이 엄청난 인파 앞에서는 다리가 풀렸는지, 마이크를 잡은 손이 떨리고 중간에 말까지 더듬었다."

    me "......"
    sys "박수 소리는 어정쩡했고, 강당 뒤편에서는 벌써부터 지루하다는 듯 하품을 하는 3학년들의 모습이 보였다."
    sys "어중간한 '성실함'이나 '봉사 정신' 따위로는 절대 이 판을 뒤집을 수 없다."

    call speech_announce from _call_speech_announce

    call speech_stage(last_line="단상 위, 핀 조명 아래에 서서 마이크를 쥐었을 때") from _call_speech_stage

    # 단상 위로 걸어 올라가는 발걸음 연출
    scene bg auditorium with dissolve
    sys "수군거리는 소리가 파도처럼 번졌다."
    sys "저 미친놈이 진짜 나왔네, 쟤 그 삭발한 애 아니야? 하는 수군거림."
    sys "나는 준비해 온 A4 용지 대본을 주머니에 쑤셔 넣었다. 그리고 양손으로 연단 끝을 꽉 쥐었다."

    label bad_end_01_choice:
    menu:
        "수백 명의 시선이 단상 위로 꽂히는 일촉즉발의 순간. 어떻게 할까?"

        "계획대로 침착하게 다음 수를 기다린다.":
            pass

        "에라 모르겠다, 마이크 잡고 본심을 다 질러버린다!":
            jump bad_end_01

    # 마이크 하울링 및 묵직한 한 방 (vpunch 활용)
    me "기호 2번, 김병연입니다." with vpunch

    sys "목소리를 깔고 단전부터 긁어내듯 내뱉은 첫마디에, 웅성거리던 강당이 순식간에 물을 끼얹은 듯 조용해졌다."

    me "방금 기호 1번 옥현 후보의 좋은 말씀, 잘 들었습니다."
    me "학생 복지, 자습실 환경 개선, 건의함 활성화... 다 좋고, 다 옳은 말입니다."

    sys "나는 고개를 들어 강당 맨 뒷줄에 팔짱을 끼고 앉아 있는 3학년들과, 앞줄의 선생님들, 그리고 저 멀리 구석에서 나를 노려보고 있을 놈들까지 한 번에 훑어보았다."

    me "그런데 솔직히 까놓고 얘기합시다."
    play sound "audio/boom_low.ogg"
    me "여러분, 그 공약들... 작년에도, 재작년에도 똑같이 들었던 얘기 아닙니까?" with hpunch

    sys "앞줄에 앉아 있던 1학년 몇몇이 흠칫하며 어깨를 움츠렸다. 3학년 쪽에서는 피식하고 웃음이 터져 나오는 소리가 들렸다."

    me "지켜지지도 않을 뻔한 거짓말, 여러분 귀에 듣기 좋으라고 읊어대려고 이 자리에 선 거 아닙니다."
    me "저는 오늘 여러분께 딱 세 가지만 약속하겠습니다."
    me "그리고 만약 제가 당선되고 나서 이 약속 중 단 하나라도 어긴다면—"

    # 자퇴빵 각오를 드러내는 클라이맥스
    me "전교생 앞에서 삭발한 이 머리 그대로, 자퇴서 쓰고 학교 나가겠습니다." with vpunch

    sys "강당 전체가 숨을 들이켜는 소리가 들렸다."
    sys "단순한 학생회장 선거가 아니라, 진짜 목숨을 건 판으로 끌고 들어가는 순간이었다."

    scene black with fade
    play sound "audio/clock_ticking.ogg" loop

    sys "그 이후, 본격적인 투표가 시작되었다."
    sys "각 반을 돌며 투표함이 채워지는 동안, 내가 할 수 있는 건 그저 긴장하며 학생회실에서 기도하는 것뿐이었다."
    sys "그때까지도 무조건 이긴다는 확신은 없었다."

    me "......"
    sys "정말 내가 지면... 이 학교를 떠나게 되는 것일까."
    sys "손끝에 식은땀이 배어 나왔다. 친구를 배신하면서까지 판을 깔아놓고도, 막상 결과가 다가오자 숨이 막힐 듯한 압박감이 밀려왔다."

    # 다음 날 개표 시작
    $ save_name = "최종장 · 개표 대역전과 당선"
    scene bg counting_room with dissolve
    stop sound fadeout(0.5)
    play sound "audio/sfx_paper_flutter.ogg"
    sys "다음 날, 마침내 개표가 시작되었다."
    sys "한 표, 두 표. 차가운 종이 스치는 소리와 함께 투표 결과가 집계되기 시작했다."
    stop sound fadeout(0.5)
    # 1. 2학년 집계 결과 (6:4 열세)
    sys "먼저 공개된 2학년의 집계 결과."
    play sound "audio/boom.ogg"
    sys "6 대 4." with hpunch
    sys "우리 쪽이 살짝 밀리는 형태였다."

    me "(아... 내가 왜 그런 내기를 받아들였을까...)"
    sys "머릿속이 하얘졌다. 같은 학년에서조차 밀리고 있다면 대체 어디서 표를 가져온단 말인가."

    # 2. 1학년 집계 결과 (5:5 동점)
    sys "이어서 1학년의 결과가 발표되었다."
    play sound "audio/boom.ogg"
    sys "5 대 5, 동점."
    sys "여전히 우리가 뒤처진 상태. 말 그대로 한치 앞을 볼 수 없는 살얼음판이었다."

    # 3. 대망의 3학년 집계 결과 (7:3 압승)
    play sound "audio/sfx_heartbeat.ogg"
    sys "그리고 대망의 3학년."
    sys "여기서도 비기거나 밀리면, 나는 내 발로 자퇴서를 쓰고 이 학교를 떠나야 한다."
    sys "그렇게 절망적인 생각을 스치듯 한 것도 잠시—"
    stop sound
    play sound "audio/sfx_idea.ogg"
    $ renpy.pause(0.5)
    sys "3학년의 집계 결과, 7 대 3." with vpunch
    sys "압도적인 표차였다."

    me "......?!"

    sys "선거 유세 당시, '10초면 됩니다'라며 쿨하게 치고 빠졌던 그 패기가 3학년 선배님들의 마음에 제대로 꽂혔던 걸까."
    sys "3학년에서의 압도적인 승리에 힘입어, 최종 합산 대략 80표 차이."
    sys "나는 기호 1번 옥현을 꺾고, 성수고등학교 전교회장의 자리를 거머쥐게 되었다." with vpunch

    # 맹천호의 축하 반응
    show chunho happy at center, bounce with dissolve
    ch "야, 김병연!! 됐어! 우리가 이겼다고!! 80표 차이다, 미친놈아!!" with hpunch

    me "......하."
    sys "그제야 꽉 막혀 있던 숨통이 트였다. 살아남았다. 아니, 이 학교의 꼭대기를 쥐었다."

    # 1. 승태, 천호와의 당선 뒤풀이
    scene bg pub_night with fade
    play music "audio/bgm_suspense_daily.ogg" fadein(0.5)
    # 잔 부딪히는 효과음 (있을 경우 주석 해제)
    # play sound "audio/glass_clink.ogg"

    sys "선거가 끝난 그날 밤, 나는 승태, 천호와 함께 술잔을 기울이며 뒤풀이를 가졌다."
    sys "물론 우린 고등학생이고 술을 마실 수 없었지만, 워낙에 어릴 때 술을 접했고\n춘천에선 암암리에 마셨기에 크게 문제가 되진 않았다."
    sys "그동안 쌓였던 압박감과 긴장이 풀리자, 시원한 술기운이 온몸으로 퍼져 나갔다."

    show chunho happy at center with dissolve
    ch "병연아, 진짜 우리가 이겼어! 야, 이거 꿈 아니지?!" with hpunch

    me "그래... 진짜 우리가 이겼어."
    me "승태야, 정말 너 덕분이다. 네가 옆에서 판을 같이 짊어져 주지 않았으면 절대 못 해냈을 거야."

    st "무슨 소리야, 네가 끝까지 안 꺾이고 들이받았으니까 이긴 거지. 자, 오늘만큼은 원 없이 마시자!"

    sys "그렇게 우리는 누구보다 뜨겁게 승리의 기분을 만끽했다."

    # 2. 용화의 떠남과 공약 100% 이행
    hide chunho with dissolve
    scene bg highschool_hallway with fade

    sys "하지만 그 기쁨도 잠시였다."
    sys "그 무렵, 나의 가장 친한 친구 용화는 그렇게 고등학교를 떠나게 되었다."
    sys "빈자리가 크게 느껴졌지만, 나에게 마냥 슬퍼할 시간은 없었다."

    sys "공약 발표에서도 얘기했듯, 나는 학생들의 불편한 부분들을 바로바로 캐치해 문제를 해결해 나갔다."
    sys "교내 공용 프린터기 설치, 그리고 화장실 변기 비데 설치."
    sys "어른들 눈에는 별거 아닌 것처럼 보였을지 몰라도, 매일 학교에서 생활하는 학생들에게는 엄청난 호평을 받았다."

    sys "그렇게 발로 뛰며 하나씩 부딪힌 끝에, 나는 성수고등학교 역사상 최초로 '모든 공약을 실천한 전교회장'으로 이름을 남기게 되었다." with vpunch
    sys "그리고 이후 전설의 전교회장 자퇴빵썰로 아직까지 회자되는 주인공이 되었다."
    scene black with fade
    stop music fadeout(2.0)
    $renpy.pause(1.0)
    # 3. 현재 시점 복귀 — 소주 한 잔과 회고 (엔딩)
    $ save_name = "최종장 · 소주 한 잔과 회고"
    play music "audio/bgm_main_menu.ogg"
    scene bg izakaya with fade
    $renpy.pause(1.0)
    sys "......"
    sys "그리고 다시, 현재의 나로 돌아왔다."
    sys "차가운 소주 한 잔을 털어 넣으며, 지나온 시간을 가만히 되짚어 본다."

    me "이 모든 이야기는... 지금까지의 내가 되는 과정이었다."
    me "지금 와서 생각해보면 정말 아무것도 아닌 이야기지만, 그 당시의 나는 아직 많이 성숙하지 못했던 것 같다."
    me "별것도 아닌 일에 목숨 걸고 싸우고, 부딪히고... 하지만 나는 전혀 후회하지 않는다."
    me "과거의 실패가 있었기에 현재의 내가 있었고, 이 모든 것이 나의 성장의 밑거름이 되었으니까."

    # 맹천호를 향한 마지막 인사
    show chunho happy at center with dissolve
    me "아, 그리고 어딘가에서 이 이야기를 보고 있을 내 친구 맹천호에게 다시 한 번 고맙다고 얘기하고 싶다."
    me "네가 곁에 있어 주었기에, 흔들리던 내가 지금의 나로 성장할 수 있었던 것 같아."
    me "고맙다, 천호야."
    hide chunho with dissolve

    # 차서진을 향한 담담한 정리
    show seojin normal at center with dissolve
    me "마지막으로 차서진... 지금 어디서 뭘 하는지는 모르겠지만."
    me "그땐 참 좋아했었는데, 도대체 나한테 왜 그랬어."
    me "......하지만 아니, 오히려 고맙다."
    me "그때의 지독했던 경험이 내 사람 보는 눈높이도 올려주었으니, 이제는 전혀 후회하지 않는다."
    hide seojin with dissolve

    label normal_end_choice:
    menu:
        "길었던 학창 시절의 이야기가 이제 막을 내리려 한다."

        "아무 일 없었다는 듯 쿨하게 뒤돌아선다.":
            pass

        "마지막까지 찌질하게 한마디 더 얹는다.":
            me "……아, 근데 솔직히 말해서 이거 하나만 짚고 넘어가자."
            me "차서진, 너 환승했던 그 놈이랑은 잘 사귀고 있냐? 설마 나보다 스펙 좋은 건 아니겠지?"
            me "그리고 옥현아, 너 그때 3학년 표 7대 3으로 털렸을 때 표정 나 아직도 가끔 술안주로 꺼내 먹는다."
            me "야, 다들 잘 들어! 내가 그때 화장실 비데 안 깔아줬으면 성수고 겨울에 다 얼어 죽었어!"
            sys "소주잔을 흔들며 구구절절 뒤끝을 늘어놓는 내 모습에 내가 창피해진걸까."
            sys "세월이 흘러도, 전교회장을 지내고 어른이 되어도—— 내 안의 찌질한 피카레스크 DNA는 끝내 성숙해지지 못했다."
            scene black with fade
            centered "[[NORMAL END. 찌질함은 영원하다]"

            menu:
                "다시 선택지로 돌아가시겠습니까?"

                "네, 선택지로 돌아간다.":
                    scene bg izakaya with fade
                    jump normal_end_choice

                "아니요, 타이틀로 돌아간다.":
                    return

    # 새로운 파트너와 앞으로의 삶
    sys "그리고 지금 내 옆에는, 내 인생 평생을 함께할 든든한 파트너를 만났다."
    sys "학창 시절의 치열했던 판은 막을 내렸지만, 내 삶은 계속된다."
    sys "이 이후, 앞으로 사회에서는 또 어떤 일들이 펼쳐질까."
    sys "나는 오늘도 매일매일을 기대하며 살아가고 있다."

    # 엔딩 크레딧 및 타이틀 복귀
    scene black with fade
    window hide
    $ renpy.notify("클릭하면 크레딧을 건너뛸 수 있습니다.")
    show ending_credits_roll at credits_scroll
    $ renpy.pause(14.5)
    hide ending_credits_roll with dissolve
    window show

    centered "{size=+10}THE END{/size}\n\n성수고 피카레스크 : 김병연의 기록"
    play sound "audio/sfx_katalk.ogg"
    sys "히든챕터 {size=+10}\"잊을 수 없는 그 날의 기억\"{/size}이 해금 되었습니다"
    $ persistent.clear = True

    menu:
        "바로 이어서 하시겠습니까?"

        "히든챕터 \"잊을 수 없는 그 날의 기억\"을 플레이한다 ":
            call scene_hidden_chapter from _call_scene_hidden_chapter

        "타이틀로 돌아간다":
            $ persistent.ending_cleared = True
            centered "{color=#ffd43b}[[CLEAR! 모든 이야기가 기록되었습니다]{/color}\n\n메인화면에 보너스 메뉴가 해금되었습니다.\n비밀번호 : {b}{color=#ffd43b}261224{/color}{/b}"
            return
    
    
    return

label bad_end_01:
    stop music
    play sound "audio/boom.ogg"
    me "솔직히 까놓고 말하겠습니다!! 나 사실 학종 생기부 한 줄 더 채우려고 나온 겁니다!!" with vpunch
    me "전교회장 공약이고 뭐고, 전 여자친구한테 복수해서 인서울 가야 된다고요! 다들 나 좀 뽑아줘!!" with vpunch

    sys "마이크를 타고 강당 천장을 울린 날것의 절규."
    sys "수백 명의 전교생이 단체로 얼어붙은 듯, 강당 안에는 숨소리조차 들리지 않는 끔찍한 정적이 내려앉았다."
    t_park "……끄윽! 김, 김병연 저 녀석…… 내 뒷목……!!"
    sys "앞줄에 앉아 있던 박 선생님이 결국 뒷목을 부여잡고 의자에서 미끄러지듯 주저앉았다."
    sys "옆에서 대기하던 천호는 조용히 내 쪽과 시선을 피하며 모르는 사람인 척 발끝만 내려다보았다."
    sys "그날 나는 후보 자격을 박탈당했고, 졸업할 때까지 ‘성수고 마이크 자폭남’으로 길이길이 기억되었다."

    scene black with fade
    centered "[[BAD END 01. 전교생 앞 이불킥 엔딩]"

    menu:
        "다시 선택지로 돌아가시겠습니까?"

        "네, 선택지로 돌아간다.":
            scene bg auditorium with fade
            jump bad_end_01_choice

        "아니요, 타이틀로 돌아간다.":
            return

