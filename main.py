import random
from datetime import datetime, timedelta, timezone
import streamlit as st

# 1. 웹 페이지의 기본 설정을 합니다. (브라우저 탭 제목 및 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 화면 맨 위에 큰 제목과 날짜 안내를 표시합니다.
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("메뉴 옆의 **별(⭐)을 직접 눌러** 1~5점 별점을 매기고, 한줄평도 남겨 보세요!")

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


# 5. ★ 모든 접속자가 함께 공유하는 서버 공용 저장소 ★
# @st.cache_resource를 붙이면 앱이 켜져 있는 동안 모든 사용자(다른 폰/PC 접속자)가
# 같은 딕셔너리 데이터를 함께 읽고 쓰므로 투표와 댓글이 실시간으로 공유됩니다!
@st.cache_resource
def get_shared_store():
    return {
        # 메뉴별로 '누가 몇 점을 줬는지' 저장 (예: {"꿀호떡": {"성실한 고양이": 5}})
        "user_ratings": {menu: {} for menu in menu_items},
        # 메뉴별 한줄평 댓글 목록 저장
        "menu_comments": {menu: [] for menu in menu_items},
    }


shared_store = get_shared_store()

# 6. 개인별 화면 상태(session_state) 초기화 (내 닉네임, 내 댓글창 열림 여부)
if "open_comments" not in st.session_state:
    st.session_state.open_comments = {menu: False for menu in menu_items}

if "nickname" not in st.session_state:
    st.session_state.nickname = make_random_nickname()


# 특정 메뉴의 '전체 평균 별점'과 '참여 인원 수'를 계산해 주는 함수입니다.
def get_average_rating(menu):
    scores = list(shared_store["user_ratings"][menu].values())
    if not scores:
        return 0.0, 0
    avg = sum(scores) / len(scores)
    return avg, len(scores)


# 상단 내 닉네임 표시, 닉네임 변경 버튼, 다른 사람 투표 반영(새로고침) 버튼
nick_col1, nick_col2, nick_col3 = st.columns([2.4, 1.1, 1.1], vertical_alignment="center")
with nick_col1:
    st.info(f"내 닉네임: **{st.session_state.nickname}**")
with nick_col2:
    if st.button("🎲 닉네임 변경", use_container_width=True):
        st.session_state.nickname = make_random_nickname()
        st.rerun()
with nick_col3:
    # 다른 친구가 투표한 최신 결과를 바로 반영해서 보고 싶을 때 누릅니다.
    if st.button("🔄 최신 반영", use_container_width=True):
        st.rerun()

st.divider()

# 7. 🏆 인기 반찬 TOP 3 시상대 영역 (전체 평균 별점 기준)
st.subheader("🏆 오늘의 인기 메뉴 TOP 3 시상대")

menu_stats = []
for menu in menu_items:
    avg_score, voter_count = get_average_rating(menu)
    menu_stats.append((menu, avg_score, voter_count))

# 평균 별점이 높은 순으로 정렬 (점수가 같으면 참여한 사람이 더 많은 메뉴 우선)
sorted_menus = sorted(menu_stats, key=lambda x: (x[1], x[2]), reverse=True)
top3 = sorted_menus[:3]

# 시상대처럼 가운데(1등)가 가장 높고, 왼쪽(2등), 오른쪽(3등) 순으로 배치합니다.
podium_cols = st.columns(3, vertical_alignment="bottom")
podium_order = [
    (1, "🥈 2등", "#E2E8F0", 75, 45),   # 왼쪽 칸: 2등
    (0, "🥇 1등", "#FEF08A", 95, 80),   # 가운데 칸: 1등
    (2, "🥉 3등", "#FED7AA", 70, 25),   # 오른쪽 칸: 3등
]

for col_idx, (rank_idx, medal_label, bg_color, img_size, step_height) in enumerate(podium_order):
    menu_name, avg_score, voter_count = top3[rank_idx]
    img_url = menu_items[menu_name]

    with podium_cols[col_idx]:
        st.markdown(
            f"""
            <div style="text-align: center;">
                <div style="font-weight: bold; font-size: 16px; margin-bottom: 6px;">{medal_label}</div>
                <img src="{img_url}" style="width: {img_size}px; height: {img_size}px; object-fit: cover; border-radius: 12px; border: 3px solid {bg_color};" />
                <div style="font-weight: bold; margin-top: 6px; font-size: 15px;">{menu_name}</div>
                <div style="color: #D97706; font-weight: bold; font-size: 14px;">⭐ {avg_score:.1f}점 <span style="color: #64748B; font-size: 12px;">({voter_count}명)</span></div>
                <div style="background-color: {bg_color}; height: {step_height}px; margin-top: 6px; border-radius: 8px 8px 0 0; display: flex; align-items: center; justify-content: center; font-weight: bold; color: #334155; font-size: 18px;">
                    {rank_idx + 1}위
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.divider()

# 8. 메뉴 목록 (그림 + 메뉴 이름 & 전체 평균 별점 + 클릭하는 별 5개 + 댓글 펼치기 버튼)
st.subheader("🍽️ 메뉴별 별점 & 한줄평")
st.caption("💡 별(⭐)을 직접 클릭하면 1점~5점이 매겨집니다. 선택한 별을 다시 누르면 취소됩니다.")

current_user = st.session_state.nickname

for menu, img_url in menu_items.items():
    # 가로 4칸 구성: [그림(1), 메뉴 이름+평균별점(2.2), 클릭하는 별 5개(1.5), 댓글 버튼(0.9)]
    col1, col2, col3, col4 = st.columns([1, 2.2, 1.5, 0.9], vertical_alignment="center")

    # 공용 저장소에서 전체 평균 별점과 참여 인원 계산
    avg_score, voter_count = get_average_rating(menu)
    # 현재 접속자(내 닉네임)가 이 메뉴에 준 별점 확인 (1~5점 또는 None)
    my_score = shared_store["user_ratings"][menu].get(current_user, None)

    with col1:
        st.image(img_url, width=70)

    with col2:
        st.markdown(f"#### {menu}")
        st.markdown(f"⭐ **평균 {avg_score:.1f}점** ({voter_count}명 참여)")

    with col3:
        # st.feedback("stars")는 클릭 가능한 별 5개를 보여 줍니다.
        # 반환값(selected_index)은 0(별1개) ~ 4(별5개) 또는 None(선택 안 함)입니다.
        # 닉네임이 바뀔 때도 각자의 별점 상태가 정확히 보이도록 key에 current_user를 포함합니다.
        selected_index = st.feedback("stars", key=f"stars_{menu}_{current_user}")

        # 방금 클릭해서 바뀐 별점(0~4 -> 1~5점)을 공용 저장소에 반영합니다.
        new_score = (selected_index + 1) if selected_index is not None else None
        if new_score != my_score:
            if new_score is None:
                shared_store["user_ratings"][menu].pop(current_user, None)
            else:
                shared_store["user_ratings"][menu][current_user] = new_score
            st.rerun()

        # 내가 몇 점을 주었는지 아래에 작게 표시합니다.
        if my_score is not None:
            st.caption(f"내 별점: {my_score}점")
        else:
            st.caption("별을 눌러 평가하세요")

    with col4:
        comment_count = len(shared_store["menu_comments"][menu])
        is_open = st.session_state.open_comments[menu]
        btn_label = f"💬 {comment_count} ▲" if is_open else f"💬 {comment_count}"

        if st.button(btn_label, key=f"toggle_{menu}", use_container_width=True):
            st.session_state.open_comments[menu] = not is_open
            st.rerun()

    # 댓글 버튼이 눌려 열림 상태(True)일 때만 해당 메뉴의 댓글창을 펼쳐서 보여 줍니다.
    if st.session_state.open_comments[menu]:
        with st.container(border=True):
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
                        kst = timezone(timedelta(hours=9))
                        now_str = datetime.now(kst).strftime("%H:%M")

                        shared_store["menu_comments"][menu].insert(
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

            comments = shared_store["menu_comments"][menu]
            if not comments:
                st.caption("아직 작성된 평이 없습니다. 첫 댓글을 남겨 보세요!")
            else:
                for item in comments:
                    st.markdown(
                        f"🐾 **{item['nickname']}** `{item['time']}` : {item['text']}"
                    )

st.divider()

# 9. (보너스 기능) 모든 메뉴의 별점 기록을 한 번에 초기화하는 버튼입니다.
if st.button("🔄 전체 별점 기록 초기화"):
    for menu in menu_items:
        shared_store["user_ratings"][menu] = {}
    st.rerun()
