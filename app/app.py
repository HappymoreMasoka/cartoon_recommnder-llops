import sys
from pathlib import Path

# Ensure project root is on PYTHONPATH
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

import streamlit as st
from dotenv import load_dotenv
from pipeline.pipeline import AnimeRecommendationPipeline

load_dotenv(dotenv_path=str(PROJECT_ROOT / ".env"), override=True)

st.set_page_config(page_title="Anime Recommender", layout="wide")
st.title("Anime Recommender System")

@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline()

try:
    pipeline = init_pipeline()
    st.success("Pipeline initialized successfully ✅")
except Exception as e:
    st.error("Pipeline failed to initialize ❌")
    st.exception(e)
    st.stop()

query = st.text_input(
    "Enter your anime preferences (e.g., light-hearted school anime)"
)

if query:
    with st.spinner("Fetching recommendations..."):
        response = pipeline.recommend(query)
        st.markdown("### Recommendations")
        st.write(response)
