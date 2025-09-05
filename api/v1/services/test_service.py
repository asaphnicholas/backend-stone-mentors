from api.v1.repository.test_repository import TestRepository
from api.v1.schemas.test_schema import TestPingResponse


class TestService:
    @staticmethod
    def ping() -> TestPingResponse:
        message = TestRepository.get_ping_message()
        return TestPingResponse(message=message)


