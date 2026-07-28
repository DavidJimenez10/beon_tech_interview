from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response

from api.config.settings import Settings
from api.dependencies import get_settings
from api.models.test import Test

router = APIRouter(
    prefix="/test_prefix",
    tags=["test_tag"],
    responses={404: {"description": "Not found"}},
)

@router.post(
    "/test",
    response_model=Test
)
async def test(settings: Annotated[Settings, Depends(get_settings)]):
    """test endpoint

    Args:
        settings (Annotated[Settings, Depends): settings dependency

    Returns:
        Response: _description_
    """
    return Response(content=f"Hello world from {settings.app_name}")
    
