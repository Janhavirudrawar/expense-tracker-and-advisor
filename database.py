import sqlite3

from datetime import date

conn = sqlite3.connect('expense.db',
    check_same_thread=False)

c = conn.cursor()



c.execute("""CREATE TABLE IF NOT EXISTS expense(
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              exp_date TEXT,
              category TEXT,
              amount INTEGER
          )  """)
conn.commit()


c.execute(""" CREATE TABLE IF NOT EXISTS income(
             id INTEGER PRIMARY KEY AUTOINCREMENT,
             exp_date TEXT,
             source TEXT,
             amount INTEGER
          ) """)
conn.commit()


def add_expense(category,amount):
    today = date.today().strftime("%Y-%m-%d")
    c.execute("INSERT INTO expense (exp_date , category , amount) VALUES (? , ? , ?) ", (today ,category , amount))
    conn.commit()


def get_expense():
   c.execute("SELECT * FROM expense")
   return c.fetchall()
#select ke baad commit nhi ata 


def get_income():
    c.execute("SELECT * FROM income")
    return c.fetchall()   


def add_income(source , amount):
    today = date.today().strftime("%Y-%m-%d")
    c.execute("INSERT INTO income (exp_date , source , amount) VALUES (? ,? , ?)",(today ,source , amount))
    conn.commit()


def total_expense():
    c.execute("SELECT SUM(amount) FROM expense")
    totalexpense = c.fetchone()[0]
    return totalexpense if totalexpense else 0


def total_income():
    c.execute("SELECT SUM(amount) FROM income")
    totalincome = c.fetchone()[0]
    return totalincome if totalincome else 0


def remaining_amount():
    expenses = total_expense()
    income = total_income()
    remainingamount = income - expenses
    return remainingamount 
    conn.commit()

def return_category():
     c.execute("SELECT category , amount FROM expense")
     rows = c.fetchall()
     return rows


# c.execute("DELETE FROM income WHERE id = 7;")
# conn.commit()