from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.errors import ErrorCode, HttpError, error_response
from app.routers import health

app = FastAPI()
app.include_router(health.router)


@app.exception_handler(HttpError)
async def handle_http_error(_request: Request, exc: HttpError):
    return error_response(exc.code, exc.details)


@app.exception_handler(StarletteHTTPException)
async def http_error(_request: Request, exc: StarletteHTTPException):
    if exc.status_code == 404:
        return error_response(ErrorCode.NOT_FOUND)
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


@app.exception_handler(Exception)
async def error_handler(_request: Request, _exc: Exception):
    return error_response(ErrorCode.INTERNAL_ERROR)
