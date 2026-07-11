from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from datetime import datetime
from fastapi import HTTPException, status, Request
from schema import CreateResponse

def create_response(request: Request, status_code: int , message : str, data = None, errors = None):
    return CreateResponse(
        status_code = status_code,
        message = message,
        data = data,
        errors = errors,
        time_stamp = datetime.now().isoformat(),
        path = request.url.path
    ).model_dump()

def register_exception_handlers(app):
    
    @app.exception_handler(Exception)
    async def create_exception(request: Request, exc: Exception):
        response = create_response(request, status.HTTP_500_INTERNAL_SERVER_ERROR, "Failed", errors = str(exc))
        return JSONResponse(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            content = response
        )

    @app.exception_handler(HTTPException)
    async def create_HTTP(request: Request, exc: HTTPException):
        response = create_response(request, exc.status_code, "Failed", errors = exc.detail)
        return JSONResponse(
            status_code = exc.status_code,
            content = response
        )

    @app.exception_handler(RequestValidationError)
    async def create_requesvalid(request: Request, exc: RequestValidationError):
        response = create_response(request, status.HTTP_422_UNPROCESSABLE_CONTENT, "Failed", errors = exc.errors())
        return JSONResponse(
            status_code = status.HTTP_422_UNPROCESSABLE_CONTENT,
            content = response
        )