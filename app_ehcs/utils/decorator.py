from functools import wraps
from flask import jsonify
from app_ehcs.utils.response import api_response


def api_wrapper(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            data = func(*args, **kwargs)

            response, status = api_response(
                True,
                "Success",
                data
            )

            return jsonify(response), status

        except Exception as e:

            print(e)

            response, status = api_response(
                False,
                "Internal Server Error",
                None,
                500
            )

            return jsonify(response), status

    return wrapper