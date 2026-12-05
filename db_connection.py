import psycopg

def get_connection():

    conn = psycopg.connect(
        host="localhost",
        dbname="vehicle_analytics",
        user="postgres",
        password="root",
        port="5432"
    )

    return conn