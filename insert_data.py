import psycopg2

def insert_data():
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="testdb",
            user="dbuser",
            password="dbpassword"
        )

        cursor = conn.cursor()

        query = """
        INSERT INTO employees (name, role)
        VALUES (%s, %s)
        """

        data = ("Siva", "DevOps Engineer")

        cursor.execute(query, data)

        conn.commit()

        print("Data inserted successfully")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    insert_data()
