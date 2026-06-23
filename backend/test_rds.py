from sqlalchemy import create_engine

DATABASE_URL = "postgresql+psycopg2://swais_app_user:Swaisuser007@swais-db-test-env.cri2kcc26kxg.ap-south-2.rds.amazonaws.com:5432/Warehouses"

try:
    engine = create_engine(
        DATABASE_URL,
        connect_args={
            "sslmode": "require",
            "connect_timeout": 10
        }
    )

    with engine.connect() as conn:
        print("RDS Connected Successfully!")

except Exception as e:
    print("ERROR:")
    print(e)