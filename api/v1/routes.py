from fastapi import FastAPI
from api.v1.controllers.test_controller import router as test_router

def setup_routes(app: FastAPI) -> None:
    """
    Setup the routes for the FastAPI application.

    Args:
        app (FastAPI): The FastAPI application instance.
    """
    # Test Routes
    app.include_router(test_router, prefix="/api/v1")