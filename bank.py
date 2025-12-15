from database import DbTask
import random
import pandas as pd
import time
import pyttsx3
import numpy as np
class BankTask:
    def balance_enquiry(self, cursor,a):
        ac = int(input('Enter your account id : '))
        q1 = f"SELECT ACCOUNT_ID FROM ACCOUNTS;"
        cursor.execute(q1)
        result = cursor.fetchall()
        result2 = []
        for i in range(len(result)):
            result2.append(result[i][0])
        if ac in result2:
            pin = int(input("Enter your pin number : "))
            q2 = f"SELECT PIN,BALANCE FROM ACCOUNTS WHERE ACCOUNT_ID={ac};"
            cursor.execute(q2)
            result = cursor.fetchall()
            print('Processing......')
            time.sleep(5)
            if pin == result[0][0]:
                print(f'Current Balance : {result[0][1]}')
            else:
                a.say("Incorrect pin number")
                a.runAndWait()
                print("Incorrect pin number.\u274C")
        else:
            print("There is no account with that ID.\u274C")
    def create_account(self,cursor,db_connect, a):
        name = input("Enter your name : ")
        ph = input('Enter your mobile number : ')
        city = input('Enter your city : ')
        q1 = f"SELECT ACCOUNT_ID FROM ACCOUNTS;"
        cursor.execute(q1)
        result = cursor.fetchall()
        result2 = []
        for i in range(len(result)):
            result2.append(result[i][0])
        ac = random.randint(1000000, 9999999)
        while ac in result2:
            ac = random.randint(1000000, 9999999)
        pin = int(input('Enter pin number : '))
        pin2 = int(input('Re-type your pin : '))
        print('Processing......')
        time.sleep(5)
        if pin == pin2:
            q2 = f"INSERT INTO ACCOUNTS VALUES ({ac},'{name}','{ph}','{city}',{pin},500,now());"
            q3 = f'CREATE TABLE {name}(TRANSACTION_ID INT PRIMARY KEY AUTO_INCREMENT, AC_ID INT, AMOUNT DECIMAL(6,2), TRANS_DATE DATETIME);'
            q4 = f"CREATE TRIGGER AFTER_INSERT_{name} AFTER INSERT ON {name} FOR EACH ROW UPDATE ACCOUNTS SET BALANCE = BALANCE + NEW.AMOUNT WHERE ACCOUNT_ID = NEW.AC_ID;"
            cursor.execute(q2)
            cursor.execute(q3)
            cursor.execute(q4)
            db_connect.commit()
            print(f"Account created successfully with account number {ac} \u2705")
            a.say("Account created successfully")
            a.runAndWait()
        else:
            print("Pin number mismatched.\u274C")
    def credit(self, cursor, db_connect,a):
        ac = int(input('Enter your account id : '))
        q1 = f"SELECT ACCOUNT_ID,HOLDER_NAME FROM ACCOUNTS;"
        cursor.execute(q1)
        result = cursor.fetchall()
        print('Processing......')
        time.sleep(5)
        result2 = []
        for i in range(len(result)):
            result2.append(result[i][0])
        if ac in result2:
            amount = int(input('Enter credit amount : '))
            q2 = f"INSERT INTO {result[0][1]} (AC_ID, AMOUNT,TRANS_DATE) VALUES ({ac}, {amount}, now());"
            cursor.execute(q2)
            db_connect.commit()
            print("Amount credited successfully.\u2705")
            a.say("Amount credited successfully")
            a.runAndWait()
        else:
            print("There is no account with that ID.\u274C")
    def debit(self,cursor,db_connect,a):
        ac = int(input('Enter your account id : '))
        q1 = f"SELECT ACCOUNT_ID,BALANCE,PIN,HOLDER_NAME FROM ACCOUNTS WHERE ACCOUNT_ID = {ac};"
        cursor.execute(q1)
        result = cursor.fetchall()
        if len(result) > 0:
            amount = int(input('Enter debit amount : '))
            pin = int(input('Enter your pin : '))
            print('Processing......')
            time.sleep(5)
            if pin == result[0][2]:
                if amount <= result[0][1]:
                    q2 = f"INSERT INTO {result[0][3]} (AC_ID,AMOUNT,TRANS_DATE) VALUES ({ac}, {-amount}, now());"
                    cursor.execute(q2)
                    db_connect.commit()
                    print("Amount debited successfully.\u2705")
                    a.say("Amount debited successfully")
                    a.runAndWait()
                else:
                    print("Insufficient funds.\u274C")
            else:
                print("Incorrect pin number.\u274C")
        else:
            print("There is no account with that ID.\u274C")
    def change_pin(self,cursor,db_connect,a):
        ac = int(input('Enter your account id : '))
        q1 = f"SELECT ACCOUNT_ID,pin FROM ACCOUNTS WHERE ACCOUNT_ID = {ac};"
        cursor.execute(q1)
        result = cursor.fetchall()
        if len(result) > 0:
            pin = int(input("Enter old pin : "))
            if pin == result[0][1]:
                pin2 = int(input("Enter new pin : "))
                pin3 = int(input("Re-type the new pin : "))
                print('Processing......')
                time.sleep(5)
                if pin2 == pin3:
                    q2 = f"UPDATE ACCOUNTS SET PIN = {pin2} WHERE ACCOUNT_ID = {ac};"
                    cursor.execute(q2)
                    db_connect.commit()
                    print("Pin changed successfully.\u2705")
                    a.say("Pin changed successfully")
                    a.runAndWait()
                else:
                    print("Mis-matched pin.\u274C")
            else:
                print("Incorrect pin number.\u274C")
        else:
            print("There is no acccount with that ID.\u274C")
    def view_transaction(self,cursor):
        ac = int(input('Enter your account id : '))
        q1 = f"SELECT ACCOUNT_ID,HOLDER_NAME FROM ACCOUNTS WHERE ACCOUNT_ID = {ac};"
        cursor.execute(q1)
        result = cursor.fetchall()
        print('Processing......')
        time.sleep(5)
        if len(result) > 0:
            q2 = f'SELECT TRANSACTION_ID,AMOUNT,TRANS_DATE FROM {result[0][1]}'
            cursor.execute(q2)
            result = cursor.fetchall()
            df = pd.DataFrame({'Transaction_id':[], 'Amount':[], 'trans_date':[]})
            for row in result:
                df.loc[len(df)] = row
            print(df)
            print("Transactions printed successfully.\u2705")
        else:
            print('There is no account with that ID.\u274C')

obj = BankTask()
obj2 = DbTask()
a = pyttsx3.init()
db_connect = obj2.creating_connection()
cursor = db_connect.cursor()
while True:
    n = int(input("1. Balance Enquiry\n2. Create Account\n3. Credit amount\n4. Debit amount\n5. Change Pin\n6. View Transactions\n7. Exit\nChoose one of the above options : "))
    if n == 7:
        print("Thank you for visiting bank.")
        break
    elif n == 1:
        obj.balance_enquiry(cursor,a)
    elif n == 2:
        obj.create_account(cursor, db_connect, a)
    elif n == 3:
        obj.credit(cursor, db_connect,a)
    elif n == 4:
        obj.debit(cursor, db_connect,a)
    elif n == 5:
        obj.change_pin(cursor,db_connect,a)
    elif n == 6:
        obj.view_transaction(cursor)
    else:
        print("Incorrect option, Choose the option from above.")

