import os
from openai import OpenAI # OpenAI 라이브러리 그대로 사용
import streamlit as st

# --- 1. OpenAI API 키 설정 ---
# secrets.toml에 OPENAI_API_KEY가 올바르게 설정되어 있어야 합니다.
client = OpenAI(
    api_key=st.secrets["OPENAI_API_KEY"],
)

st.title('🎁 제품 홍보 포스터 생성기 (텍스트 + 이미지)')
keyword = st.text_input("제품 키워드를 입력하세요. 예: 노이즈 캔슬링 헤드폰, 유기농 꿀")

if st.button('홍보 문구 및 이미지 생성하기🔥'):
    if not keyword:
        st.warning("키워드를 입력해 주세요.")
    else:
        st.write("문구를 생성 중입니다...")
        
        # --- 2. GPT-4로 홍보 문구 생성 ---
        try:
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "입력 받은 키워드에 대한 150자 이내의 솔깃한 제품 홍보 문구를 작성해줘.",
                    },
                    {
                        "role": "user",
                        "content": keyword,
                    }
                ],
                model="gpt-4", # 텍스트 생성에 GPT-4 사용
            )

            marketing_copy = chat_completion.choices[0].message.content
            st.subheader("📝 홍보 문구:")
            st.write(marketing_copy)

            st.write("이미지를 생성 중입니다... (약 20~30초 소요)")

            # --- 3. DALL-E로 이미지 생성 ---
            # DALL-E에게 보낼 이미지 프롬프트 생성
            # GPT-4가 만든 문구를 활용하여 더 구체적인 이미지를 요청할 수도 있습니다.
            image_prompt = f"'{keyword}' 제품의 고품질 광고 이미지, 사실적인 느낌, 매력적인 구도, 상품 부각. 이 제품에 대한 홍보 문구: '{marketing_copy}'"

            # DALL-E 모델 선택 및 이미지 생성 요청
            image_response = client.images.generate( # 기존 'client' 객체를 그대로 사용
                model="dall-e-3", # DALL-E 3 모델 사용
                prompt=image_prompt,
                size="1024x1024", # 이미지 크기 설정
                quality="standard", # 이미지 품질 설정 (standard 또는 hd)
                n=1, # 생성할 이미지 개수
            )

            image_url = image_response.data[0].url
            st.subheader("🖼️ 생성된 이미지:")
            st.image(image_url, caption=f"'{keyword}'에 대한 포스터 이미지")

        except Exception as e:
            st.error(f"오류가 발생했습니다: {e}")
            st.info("API 할당량을 초과했거나, 키 설정에 문제가 있을 수 있습니다. 잠시 후 다시 시도해 주세요.")