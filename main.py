import random
caps_latters='QWERTYUIOPASDFGHJKLZXCVBNM'
small_latters='qwertyuiopasdfghjklzxcvbnm'
numbers='1234567890'
symbols='!@#$%^&*()'
result_symbols=''
password=''

while True:
    count=0
    caps=False
    small=False
    num=False
    sym=False
    try: 
        count=int(input('Какой длинны пароль? '))
    except ValueError:
        print('Введите целое число')

    while True:
        sm=input('Использовать в пароле малые буквы? (y/n)')
        if sm=='y':
            small=True
            break
        elif sm=='n':
            small=False
            break
        else: 
            print('Введите (y или n)')
            
    while True:
        c=input('Использовать в пароле большие буквы? (y/n)')
        if c=='y':
            caps=True
            break
        elif c=='n':
            caps=False
            break
        else:
            print('Введите (y или n)')

    while True:
        n=input('Использовать цифры в пароле? (y/n)')
        if n=='y':
            num=True
            break
        elif n=='n':
            num=False
            break
        else:
            print('Введите (y или n)')

    while True:
        sy=input('Использовать в пароле особые символы? (y/n)')
        if sy=='y':
            sym=True
            break
        elif sy=='n':
            sym=False
            break
        else:
            print('Введите (y или n)')
        break
    if caps==False and small==False and num==False and sym==False:
        print('Не из чего пароль генерировать!')
    if small==True:
        result_symbols+=small_latters
    if caps==True:
        result_symbols+=caps_latters
    if num==True:
        result_symbols+=numbers
    if sym==True:
        result_symbols+=symbols
    for i in range(count):
        password+=random.choice(result_symbols)
    print(f'Ваш пароль: {password}')
    break