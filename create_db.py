import psycopg

host = 'localhost'
port = 5432
user = 'postgres'
password = 'postgres'

try:
    with psycopg.connect(host=host, port=port, user=user, password=password) as conn:
        conn.autocommit = True
        some = conn.execute("CREATE DATABASE client_service WITH ENCODING 'utf8';"
        )
        some.close()
except psycopg.OperationalError:
    print("Database creation failed")