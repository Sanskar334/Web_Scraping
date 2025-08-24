import Parsing as p

if __name__ == "__main__":
    company_name, emails, cleaned = p.extract_details("Raw data.html")
    p.save_to_db(company_name, emails, cleaned)