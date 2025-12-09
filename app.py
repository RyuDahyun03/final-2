import streamlit as st
from PIL import Image

from modules.photo_style import ai_style_transform
from modules.collage import create_collage
from modules.map_illustration import generate_map_illustration

st.set_page_config(page_title="AI Travel Art Studio", layout="wide")

# -----------------------------
# Custom CSS for Card UI
# -----------------------------
st.markdown("""
<style>
/* 전체 페이지 중앙 정렬 */
.center-text {
    text-align: center;
}

/* 카드 컨테이너 */
.card {
    background: #ffffff;
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
    margin-bottom: 25px;
    transition: 0.3s;
    border: 1px solid #f0f0f0;
}

/* 카드 hover */
.card:hover {
    box-shadow: 0 6px 20px rgba(0,0,0,0.12);
}

/* 큰 타이틀 */
.big-title {
    font-size: 46px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 0px;
}

/* 서브타이틀 */
.subtitle {
    text-align: center;
    font-size: 18px;
    color: #666;
    margin-top: -10px;
    margin-bottom: 30px;
}

/* 카드 제목 */
.card-title {
    font-size: 26px;
    font-weight: 600;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header Section
# -----------------------------
st.markdown("<h1 class='big-title'>✨ AI Travel Art Studio</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>여행 사진을 예술로, 기억을 작품으로.</p>", unsafe_allow_html=True)

# -----------------------------
# Layout: 카드 3개 (2 + 1 컬럼)
# -----------------------------
col1, col2, col3 = st.columns([1, 1, 1])

# ============================================================
# 1️⃣ AI PHOTO STYLE CARD
# ============================================================
with col1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>🎨 AI 포토 스타일 변환</div>", unsafe_allow_html=True)

    uploaded = st.file_uploader("사진 업로드", type=["jpg", "jpeg", "png"], key="photo")

    style = st.selectbox(
        "스타일 선택",
        ["인상주의", "우키요에", "피카소풍 큐비즘", "가우디 모자이크", "수채화", "디지털 페인팅"],
        key="style"
    )

    if uploaded and st.button("✨ 스타일 변환", key="run_style"):
        with st.spinner("이미지 생성 중..."):
            result = ai_style_transform(uploaded, style)
        st.image(result, use_column_width=True)

    st.markdown("</div>", unsafe_allow_html=True)


# ============================================================
# 2️⃣ COLLAGE CARD
# ============================================================
with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>📸 여행 콜라주 / 인생네컷</div>", unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "사진 여러 장 업로드",
        accept_multiple_files=True,
        key="collage_upload"
    )

    layout_choice = st.selectbox(
        "레이아웃",
        ["1x2", "1x3", "1x4", "2x2", "3x3"],
        key="layout"
    )

    padding = st.slider("여백", 0, 50, 10, key="padding")
    caption = st.text_input("하단 문구", "My Travel Memory", key="caption")

    if uploaded_files and st.button("✨ 콜라주 생성", key="run_collage"):
        imgs = [Image.open(f) for f in uploaded_files]
        cols, rows = map(int, layout_choice.split("x"))
        result = create_collage(imgs, (cols, rows), padding, caption)
        st.image(result, use_column_width=True)

    st.markdown("</div>", unsafe_allow_html=True)


# ============================================================
# 3️⃣ ILLUSTRATED MAP CARD
# ============================================================
with col3:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>🗺️ 일러스트 지도</div>", unsafe_allow_html=True)

    st.write("좌표를 아래처럼 입력하세요: `37.5665, 126.9780`")

    latlng_input = st.text_area(
        "여행 좌표 입력",
        "37.5665, 126.9780",
        key="coords"
    )

    map_style = st.selectbox(
        "스타일 선택",
        ["수채화", "미니멀 라인 아트", "동화책 일러스트"],
        key="map_style"
    )

    if st.button("✨ 지도 생성", key="run_map"):
        locations = []
        for line in latlng_input.split("\n"):
            try:
                lat, lng = map(float, line.split(","))
                locations.append((lat, lng))
            except:
                pass

        if not locations:
            st.error("유효한 좌표를 입력하세요.")
        else:
            with st.spinner("지도 일러스트 생성 중..."):
                result = generate_map_illustration(locations, map_style)
            st.image(result, use_column_width=True)

    st.markdown("</div>", unsafe_allow_html=True)
