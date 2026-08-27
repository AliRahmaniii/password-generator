
import random
import string           # برای گرفتن حروف الفبا بزرگ و کوچک توسط پایتون نوشته شده شده است
import os               #  ورودی روبه رو برای پاک کردن توضیحات اضافه ترمینال نوشته شده است


settings = {
    'lower': True,
    'upper': True,
    'symbol':True,
    'number':True,               # تنظیمات اولیه برای شروع برنامه
    'space': False,
    'length':8

}

PASSWORD_MIN_LENGTH = 4
PASSWOED_MAX_LANGTH = 30       # زمانی که متغیر بزرگ نوشته میشود به این منظور است که متغیر تغییر نباید بکند

def clear_screen():
    os.system('cls')            # تابع مربوط به خط 3 میباشد برای مرتب بودن ترمینال 


def get_user_password_lengte(option, default, pw_min_length = PASSWORD_MIN_LENGTH , pw_max_length = PASSWOED_MAX_LANGTH ):
    while True:
        user_input = input('Enter password lengte.' 
                        F'(default is {default}) (Enter: default): ')  #اینجا برای اینکه از خط نزنه بیرون زیر هم نوشتیم با توجه به قسمت 163

        if user_input == '':
            return default
                                             #  3این تابع برای دریافت طول پسورد تر کاربر نوشته شده است   
        if user_input.isdigit():
            user_password_length = int(user_input)
            if pw_min_length <= user_password_length <= pw_max_length:
                return int(user_input)

            print('Invalid input.')
            print(f'password length should be between {pw_min_length} and {pw_max_length}.')

        else:
            print('Invalid input. You should enter a number. ')
            
        print('Please try again. ')

def get_yes_or_no_for_settings(option, default):
    while True:
        user_input = input(f'Include {option}? '
                           F'(default is {default})'
                           '(y = yes, n = no), Enter = default: ')

        if user_input == '':
            return default
                                             # 2این تابع برای بله و خیر گرفتن از کاربر نوشته شده است
        if user_input in ['y', 'n']:
            return user_input == 'y'

        print('Invalid input. Please try again. ')
                   
def get_settings_from_user(settings):
    for option, default in settings.items():
                                             # 1این تابع برای تنظیمات اولیه برنامه نوشته شده است
        if option != 'length':
            user_choice = get_yes_or_no_for_settings(option, default)
            settings[option] = user_choice
        else:
            user_password_lengte = get_user_password_lengte(option, default)
            settings[option] = user_password_lengte

def ask_if_change_settings(settings):
    while True:
        user_answer = input('Do you want to change default settings? (y: yes, n: no, enter: yes)')
        if user_answer in ['y', 'n', '']:
            if user_answer in ['y', '']:        # قسمت اخر پروزه اضافه کردن امکان yتغییر ندادن تنظیمات توسط کاربر
                print('-' * 5, 'change settings', '-'* 5, sep='')
                get_settings_from_user(settings)
            break
        else:
            print('Invalid input.')
            print('Please try again.')

def get_random_lower_case():
    return random.choice(string.ascii_lowercase)      # مربوط به خط 2 می باشد متد حروف های بزرگ تا کوچک توسط پایتون

def get_random_upper_case():
    return random.choice(string.ascii_uppercase)

def get_random_number():
    return random.choice('0123456789')

def get_random_symbol():
    return random.choice("""~!@#$%^&*<=>?/,:"(|)[-]""")


def generate_random_char(choices):
    choice = random.choice(choices) 

    if choice == 'upper':
        return get_random_upper_case()
    if choice == 'lower':
        return get_random_lower_case()
    if choice == 'symbol':
        return get_random_symbol()
    if choice == 'number':
        return get_random_number()
    if choice == 'space':
        return ' '


def password_generator(settings):
    final_password = ''
    passwoed_length = settings['length']             #4- این تابع برای تنظیمات گرفته شده از کاربر است که کاربر
                                                                       # بداند چی چیزی در پسورد داده است

    choices = list(filter(lambda x: settings[x], ['upper', 'lower', 'symbol', 'number', 'space']))
    
    # choices = []
    # for key, value in settings.items(): 
    #     if value == True:                          # کد را تبدیل به یک خط کردیم و کد در خط بالا است 
    #         choices.append(key)
    
    for i in range(passwoed_length):
        final_password += generate_random_char(choices)

    return final_password

def ask_user_to_generator_another_password():
    while True:
        user_answer = input('Regenerator? (y: yes, n: no. enter yes: )')

        if user_answer in ['y', 'n', '']:
            if user_answer == 'n':
                return False                               # برای تولید کردن چند پسورد تابع نوشته شده است 
            return True
        else:
            print('Invalid input. (choose from: y: yes, n: no. enter yes: )')
            print('please try again. ')



def passwoed_generator_loop(settings):
    while True:
        print('-' * 20)                                   
        print(f'Generated Password: {password_generator(settings)}')     #این تابع با تابع  بالا ضمیمه هم هستند 

        if ask_user_to_generator_another_password() == False:
            break


def run():
    clear_screen()
    ask_if_change_settings(settings)
    passwoed_generator_loop(settings)
    print('Thank you for choosing us. ')

run() 