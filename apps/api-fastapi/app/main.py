from fastapi import FastAPI

from app.core.error_handlers import register_error_handlers
from app.routers import health

app = FastAPI()
register_error_handlers(app)
app.include_router(health.router)
