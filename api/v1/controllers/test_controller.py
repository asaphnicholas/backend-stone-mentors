from fastapi import APIRouter

from api.v1.services.test_service import TestService
from api.v1.schemas.test_schema import TestPingResponse


router = APIRouter(prefix="/test", tags=["Teste"])


@router.get("/ping", response_model=TestPingResponse)
async def ping() -> TestPingResponse:
    return TestService.ping()


