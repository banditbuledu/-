import streamlit as st
from google import genai

# 클라우드 금고(secrets)에서 API 키를 몰래 가져오는 안전한 코드입니다.
GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
client = genai.Client(api_key=GOOGLE_API_KEY)

st.title("🚀 우리 팀 전용 AI 어시스턴트")
st.write("Gemini 2.5 Flash 모델이 답변합니다.")

# 질문 입력창
user_input = st.text_input("질문을 입력하세요:")

# 전송 버튼
if st.button("전송"):
    if user_input:
        with st.spinner("답변을 생성하는 중..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=user_input
            )
            st.success("완료!")
            st.write(response.text)
    else:
        st.warning("질문을 먼저 입력해주세요.")