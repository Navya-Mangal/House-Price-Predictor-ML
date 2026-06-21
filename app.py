import streamlit as st
import pickle
import numpy as np
import pandas as pd
import plotly.express as px


# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="wide"
)

# ---------------- LOAD MODEL ---------------- #

model = pickle.load(open("house_price_top10.pkl", "rb"))

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:150px;
    font-weight:bold;
    background: linear-gradient(90deg,#00D4FF,#4ADE80);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.sub-title{
    text-align:center;
    font-size:22px;
    color:gray;
}

.result-card{
    background: rgba(0,255,150,0.15);
    padding:30px;
    border-radius:20px;
    border:1px solid rgba(255,255,255,0.2);
    text-align:center;
}

.footer{
    text-align:center;
    color:gray;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🏠 About Project")

st.sidebar.info("""
House Price Prediction App

Model: Random Forest Regressor

R² Score: 0.89

Built With:
- Python
- Scikit-Learn
- Streamlit
""")

# ---------------- HERO IMAGE ---------------- #
img1,img2=st.columns(2)
with img1:
    st.image("img1.jpg", width=650)
with img2:
    st.image("img2.jpg", width=650)
tab1, tab2, tab3 = st.tabs(
    ["🏠 Prediction", "📊 Insights", "ℹ️ About"]
)

# ---------------- TITLE ---------------- #

# st.markdown(
#     '<p class="main-title">🏠 House Price Predictor</p>',
#     unsafe_allow_html=True
# )
st.markdown("""
<h1 style="
text-align:center;
font-size:90px;
font-weight:800;
background: linear-gradient(90deg,#00D4FF,#4ADE80);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
">
🏠 House Price Predictor
</h1>
""", unsafe_allow_html=True)

st.markdown(
    '<p class="sub-title">AI Powered Real Estate Valuation System</p>',
    unsafe_allow_html=True
)

# ---------------- METRICS ---------------- #
with tab1:
    col1,col2,col3 = st.columns(3)

with col1:
    st.metric("Model Score", "0.89")

with col2:
    st.metric("Features", "10")

with col3:
    st.metric("Algorithm", "Random Forest")

st.divider()

# ---------------- INPUTS ---------------- #

col1,col2 = st.columns(2)

with col1:

    overall_qual = st.slider(
        "Overall Quality",
        1,10,5
    )

    gr_liv_area = st.number_input(
        "Ground Living Area",
        min_value=100,
        value=1500
    )

    second_flr_sf = st.number_input(
        "2nd Floor Area",
        min_value=0,
        value=0
    )

    bsmt_fin_sf1 = st.number_input(
        "Finished Basement Area",
        min_value=0,
        value=500
    )

    total_bsmt_sf = st.number_input(
        "Total Basement Area",
        min_value=0,
        value=800
    )

with col2:

    first_flr_sf = st.number_input(
        "1st Floor Area",
        min_value=100,
        value=1000
    )

    garage_cars = st.slider(
        "Garage Capacity",
        0,5,2
    )

    garage_area = st.number_input(
        "Garage Area",
        min_value=0,
        value=400
    )

    lot_area = st.number_input(
        "Lot Area",
        min_value=500,
        value=8000
    )

    year_built = st.number_input(
        "Year Built",
        min_value=1800,
        max_value=2025,
        value=2000
    )
    


st.info(
    "Prediction generated using Random Forest Regression."
)

# ---------------- BUTTON ---------------- #

predict_btn = st.button(
    "🔮 Predict House Price",
    use_container_width=True
)

# ---------------- PREDICTION ---------------- #

if predict_btn:

    features = np.array([[
        overall_qual,
        gr_liv_area,
        second_flr_sf,
        bsmt_fin_sf1,
        total_bsmt_sf,
        first_flr_sf,
        garage_cars,
        garage_area,
        lot_area,
        year_built
    ]])

    prediction = model.predict(features)

    price_usd = prediction[0]

    usd_to_inr = 86

    price_inr = price_usd * usd_to_inr

    # st.balloons()
    # st.snow()
    with st.spinner("Analyzing property..."):
        prediction = model.predict(features)

        st.toast("Prediction generated successfully! 🎉")

        if price_usd > 300000:
            st.balloons()

    st.markdown(f"""
    <div class="result-card">
        <h2>🏡 Estimated Price</h2>
        <h1>${price_usd:,.2f}</h1>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="
    background: rgba(0,150,255,0.15);
    padding:20px;
    border-radius:20px;
    border:1px solid rgba(0,150,255,0.3);
    text-align:center;
    margin-top:15px;
    ">
    <h3>🏘️ 🇮🇳 Approximate INR Value</h3>
    <h2>₹{price_inr:,.0f}</h2>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    house_age = 2025 - year_built

    c1,c2 = st.columns(2)

    with c1:
        st.metric(
            "🏠 House Age",
            f"{house_age} Years"
        )

    with c2:
        st.metric(
            "🚗 Garage Capacity",
            garage_cars
        )

    st.write("⭐ Property Quality Score")

    st.progress(overall_qual * 10)
    quality_df = pd.DataFrame({
    "Feature":["Quality"],
    "Score":[overall_qual]
})

    fig = px.bar(
        quality_df,
        x="Feature",
        y="Score",
        title="Property Quality Score"
    )

    st.plotly_chart(fig)


with tab3:

    st.header("About Project")

    st.write("""
    House Price Prediction using Random Forest.

    Dataset:
    Ames Housing Dataset

    Model Accuracy:
    89%

    Tech Stack:
    • Python
    • Scikit-Learn
    • Streamlit
    • Plotly
    """)

with tab2:

    st.header("Property Insights")

    st.write(
        "House quality, garage capacity and property age analysis."
    )
# ---------------- FOOTER ---------------- #

st.markdown("---")

st.markdown(
    """
    <div class="footer">
        Made with ❤️ using Streamlit <br>
        Developed by <b>Navya Mangal</b> 🚀
    </div>
    """,
    unsafe_allow_html=True
)