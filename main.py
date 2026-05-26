from fastapi import FastAPI # importing class from library
import psycopg2
from pydantic import BaseModel
from datetime import date

app = FastAPI()
connection = psycopg2.connect(
                host ='localhost',
                port ='5432',
                database ='postgres',
                user ='postgres',
                password ='postgres123'
)

cursor = connection.cursor()

class Library(BaseModel):
    name: str
    book_id: int
    book_name: str
    issue_date: date
    return_date: date

@app.get("/")
def home_page():
    return 'Welcome'

@app.get('/registry')
def registry():
    cursor.execute('SELECT * FROM library_management')
    rows = cursor.fetchall()
    result = []
    for row in rows:
        result.append({
            'id': row[0],
            'name':row[1],
            'book_id':row[2],
            'book_name':row[3],
            'issue_date':row[4],
            'return_date':row[5]
        })
    return result

@app.get('/registry/{id}')
def get_single_record(id : int):
    cursor.execute('SELECT * FROM library_management WHERE id=%s',(id,))
    row = cursor.fetchone()
    return {
        'id': row[0],
        'name':row[1],
        'book_id':row[2],
        'book_name':row[3],
        'issue_date':row[4],
        'return_date':row[5]
    }

@app.post('/registry/enter')
def add_student(record: Library):
    print(record.name)
    print(record.book_id)
    print(record.book_name)
    print(record.issue_date)
    print(record.return_date)
    print('success')
    cursor.execute('INSERT INTO library_management (name ,book_id ,book_name , issue_date , return_date) VALUES (%s,%s,%s,%s,%s)',(record.name,record.book_id,record.book_name,record.issue_date,record.return_date))
    connection.commit()

@app.put('/registry/{id}')
def update_record(id : int,record:Library):
    cursor.execute('UPDATE library_management SET name=%s,book_id=%s,book_name=%s,issue_date=%s,return_date=%s WHERE id=%s',(record.name,record.book_id,record.book_name,record.issue_date,record.return_date,id))
    connection.commit()
    return {
        'message': f'record with ID {id} Updated Successfully'
    }

@app.delete('/registry/{id}')
def delete_record(id : int):
    cursor.execute('DELETE FROM library_management WHERE id=%s',(id,))
    connection.commit()