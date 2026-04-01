from flask import Flask, request, g
from flasgger import Swagger
import uuid
import time

from app_ehcs.service.service_gen import dashboard_tebang
from app_ehcs.utils.decorator import api_wrapper
from app_ehcs.db import get_connection


app = Flask(__name__)
swagger = Swagger(app)


# ==============================
# 🔥 REQUEST LOGGING MIDDLEWARE
# ==============================
@app.before_request
def start_request():
    g.request_id = str(uuid.uuid4())
    g.start_time = time.time()


@app.after_request
def log_request(response):
    try:
        response_time = int((time.time() - g.start_time) * 1000)

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO api_ehcs_request_log (
                request_id,
                endpoint,
                method,
                status_code,
                response_time_ms,
                ip_address
            )
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (
            g.request_id,
            request.path,
            request.method,
            response.status_code,
            response_time,
            request.remote_addr
        ))

        conn.commit()
        cur.close()
        conn.close()

    except Exception as e:
        print("LOG ERROR:", e)

    response.headers["X-Request-ID"] = g.request_id
    return response


# ==============================
# 🔥 ENDPOINT
# ==============================
@app.route("/")
def home():
    return {"status": "API running"}


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/dashboard_tebang", methods=["GET"])
@api_wrapper
def get_dashboard_tebang():
    """
    Dashboard Tebang API
    ---
    tags:
      - Tebang
    parameters:
      - name: type
        in: query
        type: string
        required: false
        enum: [capacity, instruksi, detail]
        description: Filter jenis data (capacity / instruksi / detail)
    responses:
      200:
        description: Dashboard tebang data
    """

    type_param = request.args.get("type")

    return dashboard_tebang(type_param=type_param)