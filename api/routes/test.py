from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response
from langchain_core.prompts import ChatPromptTemplate

from api.config.settings import Settings
from api.dependencies import get_settings
from api.models.test import Test
from api.services.llm import llm

router = APIRouter(
    prefix="/test_prefix",
    tags=["test_tag"],
    responses={404: {"description": "Not found"}},
)

KNOWLEDGE_BASE= ["BEON.tech mission is to place the brightest tech talent in the most disruptive and innovative U.S. companies.",
                 "BEON.tech offer IT staff augmentation services for every modern tech need, from backend and frontend to AI, machine learning, DevOps and QA.",
                 "At BEON.tech, building software means far more than just filling roles — it's about creating strong relationships, empowering careers and helping people grow." ],

@router.post(
    "/test",
    response_model=Test
)
async def test(settings: Annotated[Settings, Depends(get_settings)], input):
    """test endpoint

    Args:
        settings (Annotated[Settings, Depends): settings dependency

    Returns:
        Response: _description_
    """

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful, polite, and intelligent AI assistant. Which answer questions only based on the nformation for the chunk"
        "Dont ask questions about any other topic besides beon.tech" 
        "<chunk>"
        f"{KNOWLEDGE_BASE}"
        "</chunk>"),
        ("human", "{input}")
    ])
    chain = prompt | llm
    response = await chain.ainvoke(
            {"input": input}
        )
    return Response(content=f"{response}")
    
