# MySqL 같은 파이썬 내장된 프로그램 (SQLite Viewer extention)
import sqlite3

# 전제: 이 파이썬 파일과 같은 폴더 내에 .db 파일이 하나 존재해야함

#이 파이썬 파일과 데이터 베이스 파일을 연결하여 작업 가능하게 만든다
con = sqlite3.connect("database_sample.db")
# print(con)

# 연결이 되었다면 ,연결된 파일에 SQL 구문을 전달해서 실행할 객체를 생성
cur = con.cursor()

# 테이블 생성 명령
# 이미 테이블이 존재하다면 아래 코드는 실행하지 않음 
cur.execute("CREATE TABLE customer(name TEXT, age INT)")

# 명령을 다 실행했으니, 확정시키고 연결 해제하자!

cur.execute("INSERT INTO customer (name, age) VALUES ('kim', 30)")
cur.execute("INSERT INTO customer (name, age) VALUES ('yun', 45)")

cur.execute("DELETE FROM customer WHERE name='yun'")

con.commit() # 작업 확정
con.close # 연결 해제