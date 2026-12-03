import random
from datetime import datetime, timedelta, timezone
import streamlit as st

# 1. 웹 페이지의 기본 설정을 합니다. (브라우저 탭 제목 및 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 화면 맨 위에 큰 제목과 날짜 안내를 표시합니다.
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있게 먹은 메뉴에 별점(⭐ 0.0 ~ 5.0)을 매기고, 메뉴별 한줄평도 남겨 보세요!")

# 3. 오늘의 점심 메뉴 이름과 그림 주소를 딕셔너리(사전) 형태로 묶어서 만듭니다.
menu_items = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 4. 랜덤 동물 닉네임 생성 준비
adjectives = [
    "성실한", "똑똑한", "게으른", "용감한", "수줍은",
    "명랑한", "느긋한", "호기심 많은", "다정한", "씩씩한",
    "배고픈", "행복한", "졸린", "장난꾸러기", "친절한",
]
animals = [
    "고양이", "올빼미", "돌고래", "강아지", "다람쥐",
    "펭귄", "판다", "여우", "토끼", "코알라",
    "수달", "호랑이", "알파카", "햄스터", "고슴도치",
]


def make_random_nickname():
    return f"{random.choice(adjectives)} {random.choice(animals)}"


# 별점(0.0 ~ 5.0)에 맞춰 5개의 별 아이콘 모양을 만들어 주는 함수입니다.
def render_stars(score):
    full_stars = int(score)  # 꽉 찬 별 개수
    has_half = (score - full_stars) >= 0.5  # 반쪽(0.5) 별 여부
    empty_stars = 5 - full_stars - (1 if has_half else 0)  # 빈 별 개수

    # 꽉 찬 별은 ⭐, 0.5점은 ✨, 빈 별은 ☆ 로 5개를 채워 보여 줍니다.
    return "⭐" * full_stars + ("✨" if has_half else "") + "☆" * empty_stars


# 5. 스트림릿 기억 공간(session_state) 초기화
# - ratings: 메뉴별 별점 (0.0점부터 시작, 0.5점씩 증가, 최대 5.0점)
if "ratings" not in st.session_state:
    st.session_state.ratings = {menu: 0.0 for menu in menu_items}

# - menu_comments: 메뉴별 댓글 목록 (예: {"꿀호떡": [...]})
if "menu_comments" not in st.session_state:
    st.session_state.menu_comments = {menu: [] for menu in menu_items}

# - open_comments: 메뉴별 댓글창 열림/닫힘 상태 (처음에는 모두 닫힘 False)
if "open_comments" not in st.session_state:
    st.session_state.open_comments = {menu: False for menu in menu_items}

# - nickname: 현재 접속자의 랜덤 동물 닉네임
if "nickname" not in st.session_state:
    st.session_state.nickname = make_random_nickname()

# 상단 내 닉네임 표시 및 변경 버튼
nick_col1, nick_col2 = st.columns([3, 1], vertical_alignment="center")
with nick_col1:
    st.info(f"내 닉네임: **{st.session_state.nickname}**")
with nick_col2:
    if st.button("🎲 닉네임 변경", use_container_width=True):
        st.session_state.nickname = make_random_nickname()
        st.rerun()

st.divider()

# 6. 🏆 인기 반찬 TOP 3 시상대 영역
st.subheader("🏆 오늘의 인기 메뉴 TOP 3 시상대")

# 별점이 높은 순서대로 메뉴를 정렬합니다.
sorted_menus = sorted(
    st.session_state.ratings.items(), key=lambda x: x[1], reverse=True
)
top3 = sorted_menus[:3]

# 시상대처럼 가운데(1등)가 가장 높고, 왼쪽(2등), 오른쪽(3등) 순으로 배치합니다.
# 괄호 속 '금메달/은메달/동메달' 글자를 없애고 깔끔하게 이모지와 순위만 넣었습니다.
podium_cols = st.columns(3, vertical_alignment="bottom")
podium_order = [
    (1, "🥈 2등", "#E2E8F0", 75, 45),   # 왼쪽 칸: 2등
    (0, "🥇 1등", "#FEF08A", 95, 80),   # 가운데 칸: 1등
    (2, "🥉 3등", "#FED7AA", 70, 25),   # 오른쪽 칸: 3등
]

for col_idx, (rank_idx, medal_label, bg_color, img_size, step_height) in enumerate(podium_order):
    menu_name, score = top3[rank_idx]
    img_url = menu_items[menu_name]

    with podium_cols[col_idx]:
        st.markdown(
            f"""
            <div style="text-align: center;">
                <div style="font-weight: bold; font-size: 16px; margin-bottom: 6px;">{medal_label}</div>
                <img src="{img_url}" style="width: {img_size}px; height: {img_size}px; object-fit: cover; border-radius: 12px; border: 3px solid {bg_color};" />
                <div style="font-weight: bold; margin-top: 6px; font-size: 15px;">{menu_name}</div>
                <div style="color: #D97706; font-weight: bold; margin-bottom: 6px;">⭐ {score:.1f}점</div>
                <div style="background-color: {bg_color}; height: {step_height}px; border-radius: 8px 8px 0 0; display: flex; align-items: center; justify-content: center; font-weight: bold; color: #334155; font-size: 18px;">
                    {rank_idx + 1}위
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.divider()

# 7. 메뉴 목록 (그림 + 메뉴 이름 + 별 5개 & 별점 버튼 + 댓글 펼치기 버튼 + 접이식 댓글창)
st.subheader("🍽️ 메뉴별 별점 & 한줄평")
st.caption("💡 별점 버튼을 누를 때마다 0.5점씩 올라갑니다! (최대 5.0점, 5.0점에서 한 번 더 누르면 0.0점으로 초기화)")

for menu, img_url in menu_items.items():
    # 가로 4칸 구성: [그림(1), 메뉴 이름+별 5개(2.3), 별점 +0.5 버튼(1.3), 댓글 버튼(1.0)]
    col1, col2, col3, col4 = st.columns([1, 2.3, 1.3, 1.0], vertical_alignment="center")

    current_score = st.session_state.ratings[menu]

    with col1:
        st.image(img_url, width=70)

    with col2:
        st.markdown(f"#### {menu}")
        # 현재 점수에 맞는 별 5개 모양과 숫자를 함께 보여 줍니다.
        st.markdown(f"{render_stars(current_score)} **({current_score:.1f} / 5.0)**")

    with col3:
        # 버튼을 누르면 0.5점씩 증가하고, 5.0점을 넘어가면 다시 0.0점으로 돌아옵니다.
        btn_text = f"⭐ {current_score:.1f} (+0.5)" if current_score < 5.0 else "⭐ 5.0 (만점)"
        if st.button(btn_text, key=f"rate_{menu}", use_container_width=True):
            if current_score < 5.0:
                st.session_state.ratings[menu] = round(current_score + 0.5, 1)
            else:
                st.session_state.ratings[menu] = 0.0
            st.rerun()

    with col4:
        # 현재 메뉴에 달린 댓글 개수와 열림 상태를 확인합니다.
        comment_count = len(st.session_state.menu_comments[menu])
        is_open = st.session_state.open_comments[menu]
        btn_label = f"💬 {comment_count} ▲" if is_open else f"💬 {comment_count}"

        # 버튼을 누르면 댓글창 열림/닫힘 상태가 반대로 바뀝니다(토글).
        if st.button(btn_label, key=f"toggle_{menu}", use_container_width=True):
            st.session_state.open_comments[menu] = not is_open
            st.rerun()

    # 댓글 버튼이 눌려 열림 상태(True)일 때만 해당 메뉴의 댓글창을 펼쳐서 보여 줍니다.
    if st.session_state.open_comments[menu]:
        with st.container(border=True):
            # 댓글 입력 폼
            with st.form(key=f"form_{menu}", clear_on_submit=True):
                input_col, submit_col = st.columns([4, 1], vertical_alignment="center")
                with input_col:
                    comment_text = st.text_input(
                        f"{menu} 한줄평",
                        placeholder=f"'{menu}' 맛은 어땠나요? 한줄평을 남겨 보세요!",
                        label_visibility="collapsed",
                    )
                with submit_col:
                    submitted = st.form_submit_button("등록", use_container_width=True)

                if submitted:
                    if comment_text.strip():
                        # 한국 표준시(KST)로 현재 시각을 기록합니다.
                        kst = timezone(timedelta(hours=9))
                        now_str = datetime.now(kst).strftime("%H:%M")

                        st.session_state.menu_comments[menu].insert(
                            0,
                            {
                                "nickname": st.session_state.nickname,
                                "text": comment_text.strip(),
                                "time": now_str,
                            },
                        )
                        st.rerun()
                    else:
                        st.warning("댓글 내용을 입력해 주세요!")

            # 해당 메뉴에 등록된 댓글 목록 표시
            comments = st.session_state.menu_comments[menu]
            if not comments:
                st.caption("아직 작성된 평이 없습니다. 첫 댓글을 남겨 보세요!")
            else:
                for item in comments:
                    st.markdown(
                        f"🐾 **{item['nickname']}** `{item['time']}` : {item['text']}"
                    )

st.divider()

# 8. (보너스 기능) 모든 메뉴의 별점을 한 번에 0.0점으로 되돌리는 초기화 버튼입니다.
if st.button("🔄 별점 모두 초기화"):
    for menu in menu_items:
        st.session_state.ratings[menu] = 0.0
    st.rerun()
