from app_ehcs.db import get_connection


# Helper untuk convert result ke list of dict
def fetch_to_dict(cur):
    columns = [desc[0] for desc in cur.description]
    return [dict(zip(columns, row)) for row in cur.fetchall()]


# =========================
# KAPASITAS TEBANG
# =========================
def kapasitas_tbng():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
        id_capacity ,
        TO_CHAR(tanggal_rencana_tebang, 'YYYY-MM-DD') as tanggal_rencana_tebang ,
        area ,
        plant ,
        front ,
        sistem_tebang ,
        is_active 
        FROM capacity
    """)

    data = fetch_to_dict(cur)

    cur.close()
    conn.close()

    return data


# =========================
# INSTRUKSI HEADER
# =========================
def instruksi_tebang():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
        id_instruksi ,
        id_capacity ,
        TO_CHAR(create_datetime, 'YYYY-MM-DD HH24:MI:SS') as create_datetime ,
        kec_gil ,
        jumlah_ch ,
        speed_ch ,
        kapasitas_ch ,
        jumlah_tk ,
        speed_tk ,
        kapasitas_tk ,
        jumlah_truk ,
        kapasitas_truk_mekanis ,
        kapasitas_truk_lain ,
        jumlah_truk_ext ,
        kapasitas_truk_ext ,
        kapasitas_angkut_total ,
        is_active 
        FROM instruct_hdr
    """)

    data = fetch_to_dict(cur)

    cur.close()
    conn.close()

    return data


# =========================
# INSTRUKSI DETAIL
# =========================
def instruksi_tebang_dtl():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
        id_instruksi_detail,
        id_instruksi,
        petak,
        TO_CHAR(jam, 'HH24:MI:SS') AS jam,
        inst_tebang,
        inst_angkut,
        is_active
        FROM instruct_dtl
    """)

    data = fetch_to_dict(cur)

    cur.close()
    conn.close()

    return data


# =========================
# SERVICE GABUNGAN (DASHBOARD)
# =========================
def dashboard_tebang(type_param=None):

    result = {}

    if type_param in (None, "capacity"):
        result["capacity"] = kapasitas_tbng()

    if type_param in (None, "instruksi"):
        result["instruksi"] = instruksi_tebang()

    if type_param in (None, "detail"):
        result["instruksi_detail"] = instruksi_tebang_dtl()

    return result

