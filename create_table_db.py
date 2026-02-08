import psycopg


def create_table(db_name: str, request: str):
    try:
        with psycopg.connect(
            host='localhost',
            port=5432,
            user='postgres',
            password='postgres',
            dbname=db_name
        ) as conn:
            with conn.cursor() as cursor:
                cursor.execute(request)
    except psycopg.OperationalError as e:
        print(e)



create_table('client_service',
"""
CREATE TABLE IF NOT EXISTS client (
    id SERIAL PRIMARY KEY,
    surname VARCHAR(100) NOT NULL,
    name VARCHAR(100) NOT NULL,
    patronymic VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
""")


create_table('client_service',
"""
CREATE TABLE IF NOT EXISTS address (
    id SERIAL PRIMARY KEY,
    country VARCHAR(100),
    region VARCHAR(100),
    area VARCHAR(100),
    city VARCHAR(100),
    street VARCHAR(100),
    building VARCHAR(20),
    apartment VARCHAR(20),
    entrance VARCHAR(20),
    room VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    client_id INT UNIQUE,
    CONSTRAINT fk_client FOREIGN KEY(client_id) REFERENCES client(id) ON DELETE CASCADE
);
""")


create_table('client_service',
"""
CREATE TABLE IF NOT EXISTS phone (
    id SERIAL PRIMARY KEY,
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    client_id INT,
    CONSTRAINT fk_client_phone FOREIGN KEY(client_id) REFERENCES client(id) ON DELETE CASCADE
);
""")


create_table('client_service',
"""
CREATE TABLE IF NOT EXISTS currency (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
""")


create_table('client_service',
"""
CREATE TABLE IF NOT EXISTS account (
    id SERIAL PRIMARY KEY,
    amount NUMERIC(12,2) DEFAULT 0.0,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    currency_id INT,
    CONSTRAINT fk_currency FOREIGN KEY(currency_id) REFERENCES currency(id) ON DELETE CASCADE
);
""")


create_table('client_service',
"""
CREATE TABLE IF NOT EXISTS client_account (
    client_id INT,
    account_id INT,
    PRIMARY KEY (client_id, account_id),
    CONSTRAINT fk_client_ca FOREIGN KEY(client_id) REFERENCES client(id) ON DELETE CASCADE,
    CONSTRAINT fk_account_ca FOREIGN KEY(account_id) REFERENCES account(id) ON DELETE CASCADE
);
""")

# 6. role
create_table('client_service',
"""
CREATE TABLE IF NOT EXISTS role (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
""")


create_table('client_service',
"""
CREATE TABLE IF NOT EXISTS status (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
""")


create_table('client_service',
"""
CREATE TABLE IF NOT EXISTS "user" (
    id SERIAL PRIMARY KEY,
    login VARCHAR(50) UNIQUE,
    password_hash VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    role_id INT,
    status_id INT,
    CONSTRAINT fk_role FOREIGN KEY(role_id) REFERENCES role(id),
    CONSTRAINT fk_status FOREIGN KEY(status_id) REFERENCES status(id)
);
""")

print("All tables client_service are created!")

