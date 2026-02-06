import requests
from config.config import BASE_URL,TIMEOUT
from utils.logger import logger

def get_request(endpoint, default_headers):
    url = f"{BASE_URL}{endpoint}"
    logger.info("URL ",url)
    res = requests.get(url,headers=default_headers,timeout=TIMEOUT)
    logger.info(f"status_code: {res.status_code}")
    return res

def post_request(endpoint, default_headers):
    url = f"{BASE_URL}{endpoint}"
    logger.info("URL ", url)
    res = requests.post(url,headers=default_headers,timeout=TIMEOUT,json={
      "id": 1,
      "title": "Mashood khan",
      "dueDate": "2026-02-06T11:06:58.179Z",
      "completed": True  })
    print(res.json())
    return res
