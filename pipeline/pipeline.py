from src.vector_store import VectorStore
from src.data_loader import AnimeDataLoader
from src.recommender import AnimeRecommender
from utils.logger import get_logger
from utils.custom_exception import CustomException
from config.config import GROQ_API_KEY, MODEL_NAME


logger = get_logger(__name__)


class AnimeRecommendationPipeline:
    def __init__(self, persist_dir="chroma_db"):
        try:
            logger.info("Initializing building pipeline")
            vectorstore = VectorStore(
                csv_path="", persist_directory=persist_dir)
            retriever = vectorstore.load_vectorstore().as_retriever(
                search_type="mmr",

            )
            self.recommender = AnimeRecommender(
                retriever, GROQ_API_KEY, MODEL_NAME)
            logger.info("Pipeline initialized successfully")
        except Exception as e:
            logger.error(f"Error initializing pipeline: {e}")
            raise CustomException("Error initializing pipeline", e)

    def get_recommendations(self, query: str):
        try:
            logger.info(f"Receiver a query: {query}")
            recommendations = self.recommender.get_anime(query)
            logger.info(f"Received recommendations: {recommendations}")
            return recommendations
        except Exception as e:
            logger.error(f"Error getting recommendations: {e}")
            raise CustomException("Error getting recommendations", e)
