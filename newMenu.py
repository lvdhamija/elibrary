# kya lenge hum librarian se 
# 
import newsqlconnection as sqlcon 
# //we import from newsqlconnection module to take the methods of newsqlconnection  module
con,a=sqlcon.sqlConnect()
# con = connection object
# a = cursor object
# as this sqlconnect method reurning two variables one is con(so that connection will always be eastablished and never lost) 
# taking methods of sql.connect from newsqlconnection and giving it two variables 1. con  and another to a
op = 0
# op =0 means we need to defined op, 0 means in our menu there is no 0,as condition is starts from 1 thatis why we have to give op less than 1 it can be either 0or -1 
while op<17:
    # becuse menu  humhe tab tak perform karna h jab tak ki hum apni exit vala operation na chale le
    print('...Elibrary Mysql CRUD Application...')
    # becuse we need to show this on the terminal (menu)
    print('1. Add new Book')
    print('2. Add author')
    print('3. mapping author and book')
    print('4. Display all books')
    print('5. display all authors')
    print('6. update book name')
    print('7. update book price')
    print('8. update book quantity')
    print('9. update author name')
    print('10. search book by book name')
    print('11. search book by author name')
    print('12. delete book from libray')
    print('13. display all student deatils')
    print('14. search student by roll number')
    print('15. STUDENT"s  ISSUE"s  BOOKS')
    print('16. STUDENT"s  RETURN"s  BOOKS')
    # print('5. search book')
    # print('6. issue book')
    # print('7. return book')
    print('10. exit')
    op = int(input('enter your choice: '))
    # we take op input from user
    if op == 1:
        # if user enter op = 1 then this op will be perform
        book_id=int(input("Enter book id"))
        # we take book id as input from user
        a.execute("select * from book where book_id = %s",(book_id,))
        # This runs a SQL command using the cursor (a) connected to your MySQL database.
        # SELECT * FROM book → means “get all columns from the book table.”

        # WHERE book_id = %s → is a placeholder for a variable value.

        # %s does not mean string here — it’s a general placeholder for any datatype (int, float, string, etc.) in MySQL Connector.
        # (book_id,) is a tuple containing the value that replaces %s.
        # this is the execute query which take either one or two arguments
        # one for static(fixed input)
        # two for dynamic(1. it is a string  2. tuple)
        data=a.fetchall()
        # Fetches all matching rows from the executed query.
        # Returns a list of tuples, where each tuple is one row
        # print(data)
        # print(len(data))
        if 1 == len(data):
        # a.execute query humhe check karke degi  book id exist or not,if exist which means 1== len(data)
        # means book_id already exist

            print("(((((book_id already exist))))))))")
        
        else:
        # book id not exist plz enter book id
            bookName = input('enter your book name: ')
            # mapping with book table
            price = float(input('enter the price: '))
            quantity = int(input('enter the quantity: '))
            
                       
            

            query = "insert into book values (%s,%s,%s,%s)"
            # “Insert a new record into the book table with 4 values.”
            a.execute(query,(book_id,bookName,price,quantity))
            # isme data fetchall ki query nai chalegi kyuki yaha select vali query nai h
            # this is the execute query which take either one or two arguments
            # one for static(fixed input)
            # two for dynamic(1. it is a string  2. tuple)
         
            con.commit()
            # commit the execute query
            # Saves (commits) all the changes you’ve made to the database permanently.
            print('(((BOOK ENTERED SUCCESFULLY)))')

            
            
            

        #     print('Add author')
        # author_id = int(input('enter the author id'))    
        # a.execute("select * from author where author_id = %s",(author_id,))
        # data1=a.fetchall()
        # if 1 == len(data1):
        #   print("(((((author_id already exist))))))))")
        # else:
        #     authorName = input('enter the authorname: ')
        #     description = input('enter the description')
        #     query1 = "insert into author values (%s,%s,%s)"
        #     a.execute(query1,(author_id,authorName,description))
        #     con.commit()
    elif op == 2:
            print('add author')
            author_id = int(input('enter the author id'))
            a.execute("select * from author where author_id = %s",(author_id,))
            data1 = a.fetchall()
            if 1 == len(data1):
                print("(((author_id already exist)))")
            else:
                authorName = input('enter the authorName: ')
                description = input('enter the description')
                query1 = "insert into author values (%s,%s,%s)"
                a.execute(query1,(author_id,authorName,description))
                con.commit()
                print('(((AUTHOR ADDED SUCCESSFULLY)))')
    elif op == 3:
        print('mapping author and book')
        # this is mapping table
        author_id = int(input('enter the author id'))

        a.execute("select * from author where author_id = %s",(author_id,))
        data1 = a.fetchall()
        book_id=int(input("Enter book id"))
        
        a.execute("select * from book where book_id = %s",(book_id,))
        data=a.fetchall()
        a.execute("select * from author_book where author_id = %s and book_id = %s",(author_id,book_id))

        data2 = a.fetchall()
        print(data2)
        if (1 == len(data2)):
                print("(((author_id and book_id  exist in mapping table)))")
        elif (1==len(data)) and (1== len(data1)):
                print("(((author_id and book_id  exist)))")
                a.execute("insert into author_book values(%s,%s)",(author_id,book_id))
                con.commit()  
                print('insertion complete')

        
        else:   
             print("not exist") 
    elif op == 4:
            print('display all books')
            a.execute("select * from book ")  
            data3 = a.fetchall()
            for i in data3:
                 
                print(i)  
    elif op == 5:
         print('((((((((display all authors)))))))')
         a.execute("select * from author")
         data4 = a.fetchall()
         for i in data4:
              print(i)        

    elif op == 6:
         print("(((((update book name)))))") 
         book_id = int(input('enter the book id'))
         book_name = input('enter the new  book name')
          
         a.execute('update book set book_name = %s where book_id = %s',(book_name,book_id))
         con.commit()  
        
    elif op == 7:
         print("(((update book price )))")
         book_id = int(input('enter the book id'))
         price = int(input('enter the new price of book'))
         a.execute('update book set price = %s where book_id = %s',(price,book_id))
         con.commit()
    elif op == 8:
         print("((((((((update book quantity))))))))")
         book_id = int(input('enter the book id '))
         quantity = int(input('enter the new quantity'))
         a.execute ('update book set quantity = %s where book_id = %s',(quantity,book_id))
         con.commit()
    elif op == 9:
         print("(((((((update author name)))))))") 
         author_id = int(input('enter the author id:  '))
         author_name = input('enter the new author name:  ') 
         a.execute('update author set author_name = %s where author_id = %s',(author_name,author_id) )
         con.commit()  
    elif op == 10:
         print('((search book by book name))')
         book_name = input('enter the book name')
         a.execute(('select * from book where book_name like %s'),('%'+book_name+'%',))
        #  agar humhe book name  mein kisi word(charracter) ke through search karna h toh hum LIKE command ka use karte h
        #  ('select * from book where book_name like %s') here we taking input %s is dynamic input h jo ki shift ho jaega tuple mein
        # ('%'+book_name+'%',) it is a tuple %  is a string that's why humne ise string mein likha h and then concation done 
         data4 = a.fetchall()
         for i in data4:
            print(i)
    elif op == 11:
         print('(((search book by author name)))')
         author_name = input('enter the author name ')
         a.execute('select * from author where author_name LIKE %s',('%'+author_name+'%',))
         data5 = a.fetchall()
         for i in data5:
              print(i)
    elif op == 12:
        print('delete book from library')
        book_id = int(input('enter the name of book_id which you want to delete'))
        a.execute('delete from author_book where book_id = %s',(book_id,))
        a.execute('delete from book where book_id =%s',(book_id,))
        con.commit()

    elif op == 13:
         print('((((((((display all student deatils)))))))')
         a.execute('select * from student')
         data6 = a.fetchall()
         for i in data6:
              print(i)
    elif op == 14:
         print('search student by roll number')
         student_roll_number = int(input('enter the student roll number'))
         a.execute(('select * from student where student_roll_number like %s' ),('%' +str(student_roll_number),))
     #     str concenadate with str only not with int that is reason we ('%' +str(student_roll_number)
     # student roll number ke sath  str
         data7 = a.fetchall()
         for i in data7:
             print(i)
    elif op == 15:
         print('((((((STUDENT"s  ISSUE"s  BOOKS))))))')
         id = int(input('enter the id'))
        #  humne id isleye li h kyuki humne auto increment nai lagaya h
         student_roll_number = int(input('enter the roll number'))
         book_id = int(input('enter the book_id'))
         a.execute('select * from book where book_id = %s',(book_id,))
         books=a.fetchall()
         a.execute('select * from student where student_roll_number = %s',(student_roll_number,))
         student_details = a.fetchall()
         
         if(len(student_details)==0 or len(books)== 0):
              print('(((ROLL NUMBER NOT EXIST))) OR ((book not exist))')
         else:
            extract_tuple=books.pop()
            print(extract_tuple)
            Available_quantity = extract_tuple[3]
            m = 'existing quantity'
            print(m , Available_quantity)
            if(Available_quantity==0):
                 print('(((book not available)))')
              
          #  roll number should be unique aur koun sa roll number ka inssaan lene aaya h book
          #  koun se book lene aaya h coz book id unique
          # humne book name isleye nai liya coz same book ka bhut sare name ho sakte h like first edition second edition and so on
            else:
               a.execute('select student_id from student where student_roll_number = %s',(student_roll_number,))
               #  humne fetch kiya student id from student roll number
               # kyuki borrowed table mein student id h
               data8 = a.fetchall()
               #  fetching the data (jo ki list of tuples mein aaega)
               b=data8[0]
               #  removing the list and get the data in tuple format

               c ='student id:  '
               print( c , b[0])
               #  to concatenate and to remove tuple and get the actual data
               student_id = b[0]
               #  the value come in b[0] will assingn to student_id
               a.execute('select * from borrowed where book_id = %s and student_id = %s and date_of_return is null',(book_id , student_id))
               issue_details= a.fetchall()
               print(issue_details)
               if (0< len(issue_details)):
                    print('BOOK ALREADY ISSUED TO SAME STUDENT')
               else:
                    a.execute('insert into  borrowed (id,book_id,student_id,date_of_issue) VALUES (%s,%s,%s,current_date())',(id,book_id,student_id) )
                    con.commit()
                    #  inseertion of data in dyanmic form and date to be given current date which will automatically pick the date of current date
                    a.execute('select quantity from book where book_id = %s',(book_id ,))
                    #  kitni quantity h us book ki available fetch data
                    data9 = a.fetchall()
                    d=data9[0]
                    e  = 'existing quantity :  '
                    quantity = d[0]
                    #  the value come in d[0] will assingn to quantity
                    print(e,quantity)
                    new_quantity = quantity-1
                    #  jab book issue ho gayi h then book table mein quantity kam honi chaeye
                    a.execute('update book set quantity = %s where book_id = %s ',(new_quantity,book_id))
                    #  update query chaloo so that new quantity should be updated
                    con.commit()
                    print(new_quantity)

    elif op == 16:
         print('(((student return book)))')
         book_id = int(input('enter the book_id'))    
         student_roll_number = int(input('enter the roll number'))
         a.execute('select student_id from student where student_roll_number = %s',(student_roll_number,))
         data9 = a.fetchall()
         b=data9[0]
         c ='student id:  '
         print( c , b[0])
         student_id = b[0]
         a.execute('update borrowed set date_of_return = current_date() where book_id =%s and student_id = %s and date_of_return is null',(book_id,student_id))
         con.commit()
         a.execute('select quantity from book where book_id = %s',(book_id ,))
         data9 = a.fetchall()
         d=data9[0]
         e  = 'existing quantity :  '
         quantity = d[0]
         print(e,quantity)
         new_quantity = quantity+1
         a.execute('update book set quantity = %s where book_id = %s',(new_quantity,book_id))
         con.commit()
         print(new_quantity)



        #  ##############################
        # check lagana h before issue date ki koi book same student  ko baar baar issue nai 
      
    # elif op == 6:
    #     print('issue book')
    # elif op == 7:
    #     print('return book')
    # else:
    #     print('exit')