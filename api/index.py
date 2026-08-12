import os
from fastapi import FastAPI
from supabase import create_client, Client

app = FastAPI()

# 환경 변수 로드 상태 확인용 변수
SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "")

@app.get("/")
def read_root():
    return {"message": "FastAPI on Vercel is running successfully!"}

@app.get("/debug/supabase")
def test_supabase_connection():
    url_set = bool(SUPABASE_URL)
    key_set = bool(SUPABASE_KEY)

    client_initialized = False
    init_error = None

    if url_set and key_set:
        try:
            # 환경 변수의 공백이나 줄바꿈 유입을 원천 차단하기 위해 .strip() 적용
            clean_url = SUPABASE_URL.strip()
            clean_key = SUPABASE_KEY.strip()

            # Supabase 클라이언트 초기화 시도
            supabase: Client = create_client(clean_url, clean_key)
            client_initialized = True
        except Exception as e:
            init_error = str(e)
    else:
        init_error = "SUPABASE_URL or SUPABASE_KEY is missing from environment variables."

    return {
        "supabase_url_set": url_set,
        "supabase_key_set": key_set,
        "client_initialized": client_initialized,
        "client_init_error": init_error
    }
