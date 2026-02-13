import random
x = random.randint(1,3)

paper = 1
stone = 2
knife = 3

win = 0
lose = 0
draw = 0
while win<3 and lose<3:
    user = int(input('Введите число: 1 = бумага, 2 = камень, 3 = ножницы:'))
    x = random.randint(1,3)

    if x==1 and user==3:
        print('Вы выиграли!!! Бот выбрал бумагу')
        win = win + 1

    elif x==1 and user==2:
        print('Вы проиграли:( Бот выбрал бумагу')
        lose = lose + 1

    elif x==2 and user==1:
        print('Вы выиграли!!! Бот выбрал камень')
        win = win + 1
        
    elif x==2 and user==3:
        print('Вы проиграли:( Бот выбрал камень')
        lose = lose + 1

    elif x==3 and user==2:
        print('Вы выиграли!!! Бот выбрал ножницы')
        win = win + 1

    elif x==3 and user==1:
        print('Вы проиграли:( Бот выбрал ножницы')
        lose = lose + 1
        
    elif x==user:
        print('Ничья!')
        draw = draw + 1

    elif user < 1 or user > 3:
        user = int(input('Неверный ввод. Введите число: 1 = бумага, 2 = камень, 3 = ножницы:'))


if win==3:
        print('Вы выиграли матч!!! Вы набрали 3 очка')
        print('Количество ничьих:', draw)
elif lose==3:
        print('Вы проиграли матч:( Бот набрал 3 очка')
        print('Количество ничьих:', draw)
