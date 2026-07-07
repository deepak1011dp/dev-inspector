import pymysql

from models import Database
from getpass import getpass


def get_databases():

    connection = pymysql.connect(
        host="localhost",
        user="root",
        password=getpass("MySQL Password: "),
        charset="utf8mb4",
    )

    query = """
        SELECT
            table_schema,
            ROUND(SUM(data_length + index_length)/1024/1024,2) size_mb
        FROM information_schema.tables
        GROUP BY table_schema
        ORDER BY size_mb DESC
    """

    with connection.cursor() as cursor:

        cursor.execute(query)

        rows = cursor.fetchall()

    connection.close()

    databases = []

    for db_name, size in rows:

        databases.append(
            Database(
                name=db_name,
                size_mb=float(size or 0),
            )
        )

    return databases