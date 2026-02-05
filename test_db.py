from db import engine

try:
    # Attempt to connect
    with engine.connect() as connection:
        result = connection.execute("SELECT 1")
        print("DB connection successful:", result.fetchone()[0])
except Exception as e:
    print("DB connection failed:", e)
