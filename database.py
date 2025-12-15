import mysql.connector
class DbTask:
    def creating_connection(self):
        connection = None
        try:
            connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='varshini',
                database='BANK_DETAILS',
                auth_plugin='mysql_native_password'
            )
            print('connection successfull.')
        except:
            print('Error. while connecting to the database.')
        return connection
    
obj2 = DbTask()
obj2.creating_connection()