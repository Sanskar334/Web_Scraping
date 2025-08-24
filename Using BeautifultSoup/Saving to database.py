import psycopg2
with psycopg2.connect(host = "localhost", dbname = "postgres", user = "postgres",
password = 32134, port = 5432) as connect:
    with connect.cursor() as cur:
        cur.execute("""CREATE TABLE IF NOT EXISTS contact(
                    Name INT PRIMARY KEY,
                    Email VARCHAR(255),
                    Phone_Number VARCHAR(50),
);
""")
        
        cur.execute("""INSERT INTO contact (Name, Email, Phone_Number) VALUES
(4,'Jimmy', 28, 'M');
""")