import streamlit as st
st.title('민지가 만든')
st.write('나의 첫 웹앱🙄')
# dglunch
# 1. 웹 페이지의 기본 설정을 합니다. (브라우저 탭 제목 및 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 화면 맨 위에 큰 제목과 날짜 안내를 표시합니다.
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있게 먹은 메뉴의 하트(❤️) 버튼을 눌러 응원해 주세요!")

# 구분선 추가
st.divider()

# 3. 오늘의 점심 메뉴 리스트를 만듭니다.
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 4. 각 메뉴의 하트 개수를 저장할 공간을 만듭니다.
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 점수가 초기화되지 않도록 'st.session_state'라는 특별한 기억 공간에 저장해야 합니다.
if "likes" not in st.session_state:
    # 처음 앱을 켰을 때 모든 메뉴의 하트 수를 0으로 초기화합니다.
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 메뉴를 한 줄씩 화면에 보여 주고 하트 버튼을 달아 줍니다.
for menu in menu_list:
    # 화면을 가로로 2칸(비율 3:1)으로 나눕니다. 왼쪽엔 메뉴 이름, 오른쪽엔 버튼을 둡니다.
    col1, col2 = st.columns([3, 1])

    with col1:
        # 메뉴 이름을 글자로 보여 줍니다. (글씨 크기를 보기 좋게 키웠습니다)
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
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
    for menu in menu_list:
        st.session_state.likes[menu] = 0
    st.rerun()
