from bs4 import BeautifulSoup
import re
import psycopg2

email_pattern = r"\b[A-Za-z][A-Za-z0-9._%+-]*@[A-Za-z0-9.-]+\.[A-Za-z]{2,6}\b"
phone_pattern = r"\(?\d{3}\)?[-\s.]?\d{3}[-\s.]?\d{4}"

'''Parse raw html to extract data.'''

def extract_details(file_path):
    with open("Raw data.html", "r") as f:
        html = f.read()
    soup = BeautifulSoup(html, "html.parser")

    print(f"Name: {soup.title.text}")

    company_name = soup.title.text.strip()
    emails = set(re.findall(email_pattern, soup.get_text()))
    phone_number = set(re.findall(phone_pattern, soup.get_text()))

    cleaned = [x.strip() for x in phone_number if len(re.sub(r"\D","", x)) >= 10]

    print(f"Email: {list(emails)}")
    print(f"Phone Number: {list(phone_number)}")

    return company_name, list(emails), cleaned

'''Entering Database'''

def save_to_db(company_name, emails, cleaned):
    '''Save extracted data in the database.'''
    with psycopg2.connect(host = "localhost", dbname = "postgres", user = "postgres",
    password = 32134, port = 5432) as connect:
        with connect.cursor() as cur:
            cur.execute("""CREATE TABLE IF NOT EXISTS contact(
                        Name VARCHAR(255),
                        Email VARCHAR(255),
                        Phone_Number VARCHAR(50),
                        UNIQUE(Email, Phone_Number) '''Unique keyword make sures that no duplicate rows are created.'''
);
""")
            for email, number in zip(emails, cleaned):
                cur.execute("""INSERT INTO contact (Name, Email, Phone_Number) VALUES(%s, %s, %s)
                            ON CONFLICT (Email, Phone_Number) DO NOTHING;""", (company_name, email, number))
        connect.commit()