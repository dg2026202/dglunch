import streamlit as st
st.title('민지가 만든')
st.write('나의 첫 웹앱🙄')
import random
from datetime import datetime, timedelta, timezone
import streamlit as st

# 1. 웹 페이지의 기본 설정을 합니다. (브라우저 탭 제목 및 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 화면 맨 위에 큰 제목과 날짜 안내를 표시합니다.
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있게 먹은 메뉴의 하트(❤️) 버튼을 눌러 응원해 주세요!")

# 구분선 추가
st.divider()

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

# 4. 각 메뉴의 하트 개수를 저장할 공간을 만듭니다.
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 점수가 초기화되지 않도록 'st.session_state'라는 특별한 기억 공간에 저장해야 합니다.
if "likes" not in st.session_state:
    # 처음 앱을 켰을 때 모든 메뉴의 하트 수를 0으로 초기화합니다.
    st.session_state.likes = {menu: 0 for menu in menu_items}

# 5. 메뉴를 한 줄씩 화면에 보여 주고 하트 버튼을 달아 줍니다.
for menu, img_url in menu_items.items():
    # 화면을 가로로 3칸(비율 1 : 3 : 1)으로 나눕니다.
    # 왼쪽(col1)에는 그림, 가운데(col2)에는 메뉴 이름, 오른쪽(col3)에는 하트 버튼을 둡니다.
    # vertical_alignment="center"를 쓰면 그림, 글자, 버튼의 세로 높이가 나란히 중앙 정렬됩니다.
    col1, col2, col3 = st.columns([1, 3, 1], vertical_alignment="center")

    with col1:
        # 메뉴 그림을 보여 줍니다. (width=70으로 깔끔한 썸네일 크기로 맞췄습니다)
        st.image(img_url, width=70)

    with col2:
        # 메뉴 이름을 글자로 보여 줍니다.
        st.markdown(f"#### {menu}")

    with col3:
        # 현재 메뉴에 저장된 하트 개수를 가져옵니다.
        current_likes = st.session_state.likes[menu]

        # 하트 버튼을 만듭니다. 버튼 글자에 현재 하트 수가 표시됩니다.
        # key=menu는 각 버튼이 서로 다른 버튼임을 스트림릿에게 알려 주는 이름표입니다.
        if st.button(f"❤️ {current_likes}", key=menu):
            # 버튼을 클릭하면 해당 메뉴의 하트 수를 1 증가시킵니다.
            st.session_state.likes[menu] += 1
            # 변경된 숫자를 버튼에 즉시 반영하기 위해 화면을 새로고침합니다.
            st.rerun()

# 구분선 추가
st.divider()

# 6. (보너스 기능) 모든 메뉴의 하트 수를 한 번에 0으로 되돌리는 초기화 버튼입니다.
if st.button("🔄 하트 수 모두 초기화"):
    for menu in menu_items:
        st.session_state.likes[menu] = 0
    st.rerun()

# 구분선 추가
st.divider()

# 7. 로그인 없이 남기는 급식 한줄평 (랜덤 동물 닉네임)
st.subheader("💬 오늘 급식 어땠나요? 한줄평 남기기")

# 성격을 나타내는 말과 동물 이름 리스트를 준비합니다.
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

# 랜덤 닉네임을 만들어 주는 함수입니다.
def make_random_nickname():
    return f"{random.choice(adjectives)} {random.choice(animals)}"

# 접속한 사용자에게 랜덤 동물 닉네임을 한 번 부여해 기억해 둡니다.
if "nickname" not in st.session_state:
    st.session_state.nickname = make_random_nickname()

# 작성된 댓글 목록을 저장할 공간을 만듭니다.
if "comments" not in st.session_state:
    st.session_state.comments = []

# 현재 부여된 닉네임을 보여 주고, 마음에 안 들면 바꿀 수 있는 버튼을 둡니다.
nick_col1, nick_col2 = st.columns([3, 1], vertical_alignment="center")
with nick_col1:
    st.info(f"내 닉네임: **{st.session_state.nickname}**")
with nick_col2:
    if st.button("🎲 닉네임 변경"):
        st.session_state.nickname = make_random_nickname()
        st.rerun()

# 댓글 입력 폼을 만듭니다. (엔터키 또는 등록 버튼을 누르면 제출됩니다)
with st.form(key="comment_form", clear_on_submit=True):
    comment_text = st.text_input(
        "급식 소감",
        placeholder="예: 꿀호떡이 바삭하고 달콤해서 최고였어요!",
        label_visibility="collapsed",
    )
    submitted = st.form_submit_button("✏️ 댓글 등록")

    if submitted:
        # 빈 칸만 입력한 경우가 아니라면 댓글 목록에 추가합니다.
        if comment_text.strip():
            # 스트림릿 클라우드 서버(해외 시간)에서도 한국 시간으로 표시되도록 맞춥니다.
            kst = timezone(timedelta(hours=9))
            now_str = datetime.now(kst).strftime("%H:%M")

            # 최신 댓글이 맨 위에 보이도록 리스트의 0번째(맨 앞)에 넣습니다.
            st.session_state.comments.insert(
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

# 8. 등록된 댓글 목록을 화면에 보여 줍니다.
st.write(f"**전체 댓글 ({len(st.session_state.comments)}개)**")

if not st.session_state.comments:
    st.caption("아직 작성된 평이 없습니다. 첫 번째로 급식 평을 남겨 보세요!")
else:
    for item in st.session_state.comments:
        # 말풍선 모양(st.chat_message)을 활용해 깔끔하게 댓글을 표시합니다.
        with st.chat_message("user", avatar="🐾"):
            st.markdown(f"**{item['nickname']}** · `{item['time']}`")
            st.write(item["text"])
