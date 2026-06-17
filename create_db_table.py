import pymysql
import db_connect2 as dbc

def create_db():
    query = 'create database if not exists pavan_db'
    try:
        connection = dbc.db_connect()
        cursor = connection.cursor()
        result = cursor.execute(query)
        connection.commit()
        if result == 1:
            print('database created sucessfully')
        else:
            print('database already exixts')
    except Exception as e:
        print('erroe while creating database: {e}')
        
def create_table():
    query = 'create table if not exists emp(id int primary key auto_increment, name varchar(20), age int, salary float, phone bigint unique)'
    try:
        connection = dbc.db_connect()
        cursor = connection.cursor()
        result = cursor.execute(query)
        connection.commit()
        cursor.close()
        #connection.close()
        dbc.db_disconnect(connection)
        if result == 1:
            print('Table created')
        else:
            print('Table already exists')

    except Exception as e:
        print('Table creation failed', e)