import random
from datetime import datetime, timedelta, timezone
import streamlit as st

# 1. 웹 페이지의 기본 설정을 합니다. (브라우저 탭 제목 및 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 화면 맨 위에 큰 제목과 날짜 안내를 표시합니다.
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("메뉴마다 내 별점(0.0 ~ 5.0)을 매기면 **모두가 함께 투표한 평균 별점**이 계산됩니다!")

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


# 평균 별점(0.0 ~ 5.0)에 맞춰 5개의 별 아이콘 모양을 만들어 주는 함수입니다.
def render_stars(score):
    # 0.5 단위로 반올림해서 별 모양을 자연스럽게 표현합니다.
    rounded = round(score * 2) / 2
    full_stars = int(rounded)  # 꽉 찬 별 개수
    has_half = (rounded - full_stars) >= 0.5  # 반
