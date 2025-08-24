import requests
import time
from fake_useragent import UserAgent

session = requests.session()
ua = UserAgent()
headers = {
    "User-Agent": ua.random,
    "Accept-Language": "en-US, en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "referer": "https://www.google.com"
}

time.sleep(2)
url = session.get("https://www.realestateprosfl.com/", headers = headers)
with open("Raw data.html", "w", encoding = "utf-8") as f:
    f.write(url.text)