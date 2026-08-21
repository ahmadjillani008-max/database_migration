from app.database.connection import engine

try:
    with engine.connect():
        print("Connected to PostgreSQL successfully!")
except Exception as e:
    print(e)