import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

import streamlit as st
import random
from fractions import Fraction

st.set_page_config(page_title="분수 크기 비교", page_icon="🍕")

st.title("🍕 분모가 다른 분수의 크기 비교")

# 랜덤 문제 데이터
problems = [
    {
        "title": "피자 가게",
        "name1": "민지",
        "name2": "수진",
        "whole1": 8,
        "part1": 3,
        "whole2": 4,
        "part2": 2,
        "text": "민지는 8조각 피자 중 3조각을 먹었고, 수진이는 4조각 피자 중 2조각을 먹었습니다."
    },
    {
        "title": "물병 비교",
        "name1": "지우",
        "name2": "하린",
        "whole1": 6,
        "part1": 4,
        "whole2": 3,
        "part2": 2,
        "text": "지우는 물병의 4/6만큼 물을 채웠고, 하린이는 2/3만큼 물을 채웠습니다."
    },
    {
        "title": "피자 파티",
        "name1": "서연",
        "name2": "유진",
        "whole1": 10,
        "part1": 5,
        "whole2": 5,
        "part2": 3,
        "text": "서연이는 10조각 피자 중 5조각을 먹었고, 유진이는 5조각 피자 중 3조각을 먹었습니다."
    },
    {
        "title": "물병 채우기",
        "name1": "준호",
        "name2": "도윤",
        "whole1": 8,
        "part1": 3,
        "whole2": 4,
        "part2": 1,
        "text": "준호는 물병의 3/8만큼 물을 채웠고, 도윤은 1/4만큼 물을 채웠습니다."
    }
]

# 랜덤 문제 생성
if "problem" not in st.session_state:
    st.session_state.problem = random.choice(problems)

if st.button("🎲 새로운 문제"):
    st.session_state.problem = random.choice(problems)

data = st.session_state.problem

st.header(data["title"])
st.write(data["text"])

st.subheader("1️⃣ 먼저 예상해 보기")

guess = st.radio(
    "누가 더 많다고 생각하나요?",
    [data["name1"], data["name2"], "같다"]
)

reason = st.text_area(
    "그렇게 생각한 이유를 적어보세요."
)

if st.button("통분해서 비교하기"):

    f1 = Fraction(data["part1"], data["whole1"])
    f2 = Fraction(data["part2"], data["whole2"])

    common = data["whole1"] * data["whole2"]

    num1 = data["part1"] * data["whole2"]
    num2 = data["part2"] * data["whole1"]

    st.subheader("2️⃣ 분수로 나타내기")

    st.write(
        f"{data['name1']} : {data['part1']}/{data['whole1']}"
    )

    st.write(
        f"{data['name2']} : {data['part2']}/{data['whole2']}"
    )

    st.subheader("3️⃣ 통분하기")

    st.write(
        f"{data['part1']}/{data['whole1']} = {num1}/{common}"
    )

    st.write(
        f"{data['part2']}/{data['whole2']} = {num2}/{common}"
    )

    st.subheader("4️⃣ 크기 비교")

    if f1 > f2:
        answer = data["name1"]
    elif f2 > f1:
        answer = data["name2"]
    else:
        answer = "같다"

    st.success(f"정답 : {answer}")

    st.info(
        "통분은 분수의 크기를 바꾸는 것이 아니라 "
        "분모를 같게 만들어 비교하기 쉽게 하는 과정입니다."
    )

st.subheader("5️⃣ 오늘 배운 점")

st.text_area(
    "통분이 왜 필요한지 한 문장으로 적어보세요."
)
