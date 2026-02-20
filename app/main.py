from fastapi import FastAPI
from app.api.auth_routes import router
from app.middleware.request_logger import RequestLoggerMiddleware
from app.core.database import Base, engine

from app.models.user import User
from app.models.role import Role

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.add_middleware(RequestLoggerMiddleware)

app.include_router(router)