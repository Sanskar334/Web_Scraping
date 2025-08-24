from bs4 import BeautifulSoup
import re

email_pattern = r"[\w.+-]+@[\w-]+\.[\w.-]+"
phone_pattern = r"(?<!\d)(?:\+?\d{1,3}[-\s]?)?(?:\(?\d{2,4}\)?[-\s]?)?\d{3,5}[-\s]?\d{4,6}(?!\d)"
with open("Raw data.html", "r") as f:
    html = f.read()
soup = BeautifulSoup(html, "html.parser")

print(soup.title.text)
emails = set(re.findall(email_pattern, soup.get_text()))
phone_number = set(re.findall(phone_pattern, soup.get_text()))
cleaned = [x.strip() for x in phone_number if len(re.sub(r"\D","", x)) >= 10]

print(f"Email: {list(emails)}")
print(f"Phone Number: {list(phone_number)}")