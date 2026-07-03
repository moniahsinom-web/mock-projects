from sqlalchemy import create_engine
from sqlalchemy.engine import URL


def connect_database():

    connection_url = URL.create(
        drivername="mysql+pymysql",
        username="root",
        password="123Abcd@",
        host="localhost",
        database="customerdb"
    )

    engine = create_engine(connection_url)

    return engine


def save_to_database(df):

    engine = connect_database()

    df.to_sql(
        "customers",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data Stored Successfully In MySQL")