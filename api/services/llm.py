import os

from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_google_genai import ChatGoogleGenerativeAI

from api.dependencies import get_settings

settings = get_settings()

llm = ChatGoogleGenerativeAI(
    model=settings.model,
    temperature=settings.temperature,
    google_api_key=settings.google_api_key.get_secret_value()
)