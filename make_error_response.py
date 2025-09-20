from json import dumps
from flask import Response


def make_error_response(status_code=500, message='', error_code=0):
    error = {
        "status": status_code,
        "data": {
            "error_code": error_code,
            "message": message,
        }
    }
    return Response(dumps(error), status_code, content_type='application/json')