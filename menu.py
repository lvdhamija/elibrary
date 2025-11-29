op =0
while op<8:
    print('---Elibrary Mysql CRUD application-----')
    print('1. Add New Book')
    print('2. Display all books/Generate report')
    print('3. Update Book Details')
    print('4. Delete book')
    print('5. Search book')
    print('6. Issue book')
    print('7. Return book')
    print('8. exit')
    op = int(input('enter your choice'))
    if op == 1:
        print('1. Add New Book')
    elif op == 2:
        print('2. Display all books/Generate report')
    elif op == 3:
        print('3. Update Book Details')
    elif op == 4:
        print('4. Delete book')
    elif op == 5:
        print('5. Search book')
    elif op == 6:
        print('6. Issue book')
    elif op ==7:
        print('7. Return book')
    else:
        print('8. exit')