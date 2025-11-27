import pymysql
import env

def connect_database():
    try:
        connection = pymysql.connect(
            host=env.host,
            port=env.port,
            user=env.user,
            password=env.password,
            database=env.database,
            cursorclass=pymysql.cursors.DictCursor
        )
        print("Successfully connected...")
        print("#" * 20)

        return connection
        
    except Exception as ex:
        print("Connection refused...")
        print(ex)

def insert_books(connection, valid_books):
    try:
        with connection.cursor() as cursor:
            print("Data loading ...")
            for book in valid_books:
                insert_query = '''
                    INSERT INTO `books` (id, title, author, genre, publisher, year, price) 
                    VALUES (%s, %s, %s, %s, %s, %s, %s);'''
                cursor.execute(insert_query, [book.get('id'), book.get('title'), book.get('author'), book.get('genre'),book.get('publisher'), book.get('year'),book.get('price')])
                
            connection.commit()
            print("Data loading is completed.","Count: ", len(valid_books), " records" )

    except Exception as ex:
        print("Loaded data failed")
        print(ex)