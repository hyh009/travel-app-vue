from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.errors import ErrorCode, HttpError, error_response


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(_request: Request, _exc: RequestValidationError):
        return error_response(ErrorCode.VALIDATION_FAILED)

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
