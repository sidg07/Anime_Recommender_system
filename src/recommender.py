

from langchain_groq import ChatGroq

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from src.prompt_template import get_anime_prompt


class AnimeRecommender:

    def __init__(self, retriever, api_key: str, model_name: str):

        # Initialize LLM
        self.llm = ChatGroq(
            api_key=api_key,
            model=model_name,
            temperature=0
        )

        # Load prompt template
        self.prompt = get_anime_prompt()

        # Build RAG pipeline (Replacement for RetrievalQA)
        self.qa_chain = (
            {
                "context": retriever,
                "question": RunnablePassthrough()
            }
            | self.prompt
            | self.llm
        )

    def get_anime(self, query: str):

        response = self.qa_chain.invoke(query)

        # Groq returns AIMessage object
        return response.content
