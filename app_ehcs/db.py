from dotenv import load_dotenv
import os
import psycopg2

load_dotenv()


def get_connection():
    conn = psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        options='-c statement_timeout=60000'  # 60 detik
    )
    return conn


# # =========================
# # TEST CONNECTION
# # =========================
# def test_connection():
#     try:
#         conn = get_connection()
#         cur = conn.cursor()

#         # Test sederhana
#         cur.execute("SELECT 1;")
#         result = cur.fetchone()

#         print("✅ Koneksi PostgreSQL berhasil!")
#         print("Test query:", result)

#         # Test info database
#         cur.execute("SELECT current_database(), current_user;")
#         db_info = cur.fetchone()

#         print("Database:", db_info[0])
#         print("User:", db_info[1])

#         cur.close()
#         conn.close()

#     except Exception as e:
#         print("❌ Koneksi gagal!")
#         print("Error:", str(e))


# # =========================
# # MAIN
# # =========================
# if __name__ == "__main__":
#     test_connection()