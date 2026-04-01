from datetime import datetime
import uuid


def api_response(success, message, data=None, status_code=200):

    response = {
        "success": success,
        "statusCode": status_code,
        "message": message,
        "data": data,
        "meta": {
            #"timestamp": datetime.utcnow().isoformat(sep=' '),
            #"timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S") ,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S") ,
            "session_id": f"REQ-{uuid.uuid4().hex[:8]}"
        }
    }

    return response, status_code