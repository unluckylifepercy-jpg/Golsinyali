import streamlit as st

st.set_page_config(page_title="Gol Sinyali", page_icon="⚽", layout="centered")

st.title("⚽ Gol Sinyali")

st.write("Maç bilgilerini gir:")

col1, col2 = st.columns(2)

with col1:
    xg = st.number_input("xG (Takım)", value=1.65, step=0.05)
    momentum = st.slider("Momentum (0-100)", 0, 100, 68)

with col2:
    shots = st.number_input("Son 10 Dakika Şut", value=5, step=1)
    tempo = st.slider("Tempo (0-100)", 0, 100, 72)

if st.button("🚨 Gol Sinyali Hesapla", type="primary"):
    score = (xg * 30) + (momentum * 0.5) + (shots * 8) + (tempo * 0.15)
    score = max(0, min(100, score))

    if score >= 78:
        st.error(f"🔴 GOL ÇOK YAKIN!\n\n**Sinyal Skoru: {score:.1f}/100**")
    elif score >= 60:
        st.warning(f"🟠 Güçlü Gol Sinyali\n\n**Sinyal Skoru: {score:.1f}/100**")
    elif score >= 40:
        st.info(f"🟡 Orta Seviye Sinyal\n\n**Sinyal Skoru: {score:.1f}/100**")
    else:
        st.success(f"🔵 Düşük İhtimal\n\n**Sinyal Skoru: {score:.1f}/100**")
