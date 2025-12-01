import utils as u

def caesar_ru_crypt(text, key):

    k = key % 33

    t = text.upper()
    t = u.del_all_nonletters(t)
    res = []
    for i in t:
        if (k + ord(i) > ord('Я')):
            bias = ord('Я') - ord('А') - k + ord(i)
        else:
            bias = k + ord(i)
        res.append(chr(bias))

    return ''.join(res)

def caesar_ru_encrypt(text, key):
    if key > 33: k = 33 % k
    else: k = key

    t = text.upper()
    t = u.del_all_nonletters(t)
    res = []
    for i in t:
        if (ord(i) - k < ord('А')):
            bias = ord('Я') - (ord('А') - ord(i) + k)
        else:
            bias = ord(i) - k
        
        res.append(chr(bias))

    return ''.join(res)


t1 = caesar_ru_crypt("В начале было слово и слово было Бог",3)
print(t1)
t2 = caesar_ru_encrypt(t1, 3)
print(t2)

import utils as u  # Импортируем модуль utils как 'u'

"""
    Функция шифрует русский текст методом Цезаря.
    
    :param text: исходный текст
    :param key: ключ шифрования (смещение букв)
    :return: зашифрованный текст
"""
def caesar_ru_crypt(text, key):

    k = key % 33  # Определяем фактическое смещение (количество русских букв в алфавите - 33)

    t = text.upper()  # Приводим весь текст к верхнему регистру
    t = u.del_all_nonletters(t)  # Удаляем все символы кроме букв (используя функцию del_all_nonletters из модуля utils)
    res = []  # Создаем пустой список для хранения результата

    for i in t:  # Проходим по каждой букве текста
        # Если смещение буквы выходит за пределы русского алфавита ("Я"), делаем перенос по кругу
        if (k + ord(i)) > ord('Я'):
            bias = ord('Я') - ord('А') - k + ord(i)  # Вычисляем новую позицию буквы
        else:
            bias = k + ord(i)  # Просто добавляем смещение
            
        res.append(chr(bias))  # Преобразуем числовое значение обратно в символ и добавляем в результат

    return ''.join(res)  # Возвращаем строку из списка символов

"""
    Функция расшифровывает текст, зашифрованный методом Цезаря.
    
    :param text: зашифрованный текст
    :param key: ключ шифрования (смещение букв)
    :return: расшифрованный текст
"""
def caesar_ru_encrypt(text, key):

    k = 33 % key  # Учитываем случаи, когда ключ больше длины алфавита

    t = text.upper()  # Приводим текст к верхнему регистру
    t = u.del_all_nonletters(t)  # Удаляем лишние символы
    res = []  # Создаем пустой список для результата

    for i in t:  # Проходим по каждому символу текста
        # Если смещение выводит букву за начало алфавита ("А"), выполняем перенос назад
        if (ord(i) - k) < ord('А'):
            bias = ord('Я') - (ord('А') - ord(i) + k)  # Переносим букву по кругу
        else:
            bias = ord(i) - k  # Просто снимаем смещение
            
        res.append(chr(bias))  # Добавляем полученный символ в результат

    return ''.join(res)  # Возвращаем итоговую строку


# Тестируем функции
t1 = caesar_ru_crypt("В начале было слово и слово было Бог", 3)  # Шифруем текст с ключом 3
print(t1)  # Печать зашифрованного текста

t2 = caesar_ru_encrypt(t1, 3)  # Расшифровываем зашифрованный текст с тем же ключом
print(t2)  # Печать расшифрованного текста