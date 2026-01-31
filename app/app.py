import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline

from dotenv import load_dotenv
load_dotenv()


@st.cache_resource
def load_pipeline():
    return AnimeRecommendationPipeline()


pipeline = load_pipeline()

query = st.text_input(
    "Enter your query: for example give me some action anime")

st.title("Anime Recommendation System")


if query:
    with st.spinner("Fetching recommendations for you....."):
        recommendations = pipeline.get_recommendations(query)
        st.markdown("## Anime Recommendations:")

        st.write(recommendations)

if st.button("claer"):
    st.clear()
