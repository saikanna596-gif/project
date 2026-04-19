import pymysql as p

def connect_server():
    return p.connect(
        host="localhost",
        user="root",
        password="root@123",
        database="mysql",
        cursorclass=p.cursors.DictCursor
    )



conn = connect_server()

print(conn.get_server_info())