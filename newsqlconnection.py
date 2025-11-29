import mysql.connector as m;
# //import because we need  to cearte connection mysql

def sqlConnect():
    con = m.connect(host ='localhost', user ='root', password ='10111991',database ='elibrary')
    cur = con.cursor()
    return con,cur