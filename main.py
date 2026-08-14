from pyscript import display, document

fullname = 'Viktoria Alessandra L. Camitan'  # string
ag3_a = 15  # integer
h8th = 170  # integer
count_ries = ['Greece', 'Switzerland', 'Ireland']  # list
stu_denttype = False  # boolean
dictionary = {
    'color': 'green',
    'car_brand': 'Toyota',
    'shoe_size': '11',
    'best_friend': 'Ernest Mundo'
}  # dictionary
fav_fruits = {'dragonfruit', 'peach', 'mango', 'strawberry', 'avocado'}  # set
days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')  # tuple

display(
    f'''Yahoooo! My name is <i>{fullname}</i>.<br>  I am {ag3_a} years old.<br>  I am {h8th} cm tall. <br>  My dream countries are {count_ries}.<br> Student type: {stu_denttype}.<br> Here are more info about me! {dictionary}.<br>  My favorite fruits are {fav_fruits}.<br>   The days of the week are {days}.
    ''',  target='result')
