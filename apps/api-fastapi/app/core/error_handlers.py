from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.errors import ErrorCode, HttpError, error_response


def field_errors(exc: RequestValidationError) -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    for err in exc.errors():
        field = str(err["loc"][-1])
        result.setdefault(field, []).append(err["msg"])
    return result


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(_request: Request, exc: RequestValidationError):
        return error_response(
            ErrorCode.VALIDATION_FAILED,
            {
                "fieldErrors": field_errors(exc),
                "formErrors": [],
            },
        )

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
