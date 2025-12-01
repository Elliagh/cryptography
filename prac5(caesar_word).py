import utils as u

'''
1. удалить повторы
2. сделать алфавит
3. сместить на ключ
4. создать таблицу шифрования

'''
alph = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

def caesar_word_ru_crypt(text, word, key):
    
    t = text.upper()
    t = u.del_all_nonletters(t)
    str = u.del_repeat_in_str(word.upper())
    k = key % 33
    crypt_table = []
    
    crypt_table = str+alph
    crypt_table = u.del_repeat_in_str(crypt_table)
    crypt_dict = {}
    for i in range(len(crypt_table)):
        if (i+k < len(crypt_table)):
            crypt_dict[crypt_table[i]] = alph[i+k]
        else:
            crypt_dict[crypt_table[i]] = alph[i+k -len(crypt_table)]
    
    cipher = []
    for i in t:
        if i in crypt_dict:
            cipher.append(crypt_dict[i])

    return "".join(cipher)


def caesar_word_ru_encrypt(text, word, key):
    
    t = text.upper()
    str = u.del_repeat_in_str(word.upper())
    k = key % 33
    crypt_table = []
    
    crypt_table = str+alph
    crypt_table = u.del_repeat_in_str(crypt_table)
    crypt_dict = {}
    
    for i in range(len(alph)):
        crypt_dict[alph[i]] = crypt_table[i-k]
    
    cipher = []
    for i in t:
        if i in crypt_dict:
            cipher.append(crypt_dict[i])

    return "".join(cipher)

t1 = "Пояснимэтотметодшифрованиянапримере"
w = "Беженец"
t2 = caesar_word_ru_crypt(t1, w, 5)
print(t2)
print(caesar_word_ru_encrypt(t2, w, 5))

import utils as u  # Подключаем модуль utils под именем 'u'.

# Русская версия алфавита
alph = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

'''
    Эта функция шифрует текст, используя метод Цезаря с ключевым словом.
    :param text: Исходный текст для шифровки.
    :param word: Ключевое слово, которое влияет на порядок букв в новом алфавите.
    :param key: Ключ (смещение).
    :return: Зашифрованный текст.
'''
def caesar_word_ru_crypt(text, word, key):

    t = text.upper()  # Приводим текст к верхнему регистру.
    t = u.del_all_nonletters(t)  # Удаляем все неписьменные символы (функция из модуля utils).
    str = u.del_repeat_in_str(word.upper())  # Обрабатываем ключевое слово: удаляем дублирующиеся буквы и приводим к верхнему регистру.
    k = key % 33  # Рассчитываем реальный сдвиг ключа относительно размера русского алфавита (33 буквы).
    crypt_table = []  # Список для построения криптографической таблицы.

    # Формируем новый алфавит, объединяя ключевое слово и стандартный алфавит.
    crypt_table = str + alph
    crypt_table = u.del_repeat_in_str(crypt_table)  # Исключаем повторяющиеся буквы из таблицы.
    crypt_dict = {}  # Словарь для соответствия оригинальных букв новым позициям.

    # Заполняем словарь шифрования: каждая оригинальная буква сопоставляется с буквой, смещенной на k позиций вперед.
    for i in range(len(crypt_table)):
        if (i + k < len(crypt_table)):  # Проверяем, не выйдет ли индекс за границы алфавита.
            crypt_dict[crypt_table[i]] = alph[i + k]
        else:
            crypt_dict[crypt_table[i]] = alph[(i + k) - len(crypt_table)]  # Выполняем циклический сдвиг.

    cipher = []  # Списка для зашифрованного текста.
    for i in t:  # Проходим по каждой букве текста.
        if i in crypt_dict:  # Если буква присутствует в таблице шифрования.
            cipher.append(crypt_dict[i])  # Добавляем соответствующую зашифрованную букву.

    return "".join(cipher)  # Объединяем элементы списка в единую строку и возвращаем результат.

'''
    Эта функция расшифровывает текст, зашифрованный предыдущим способом.
    :param text: Зашифрованный текст.
    :param word: То же самое ключевое слово, использованное при шифровании.
    :param key: Тот же самый ключ.
    :return: Расшифрованный текст.
'''
def caesar_word_ru_encrypt(text, word, key):

    t = text.upper()  # Приводим текст к верхнему регистру.
    str = u.del_repeat_in_str(word.upper())  # Обрабатываем ключевое слово.
    k = key % 33  # Используем тот же принцип расчета реального значения ключа.
    crypt_table = []  # Начинаем формировать криптографическую таблицу заново.

    # Аналогично предыдущей функции формируем таблицу и исключаем повторяющиеся буквы.
    crypt_table = str + alph
    crypt_table = u.del_repeat_in_str(crypt_table)
    crypt_dict = {}  # Новый словарь для дешифрации.

    # Заполняем словарь дешифрования: каждую букву стандартного алфавита сопоставляем с соответствующей буквой из криптографической таблицы, смещённой на -k позиций.
    for i in range(len(alph)):
        crypt_dict[alph[i]] = crypt_table[i - k]

    cipher = []  # Лист для сохранения результатов дешифровки.
    for i in t:  # Для каждой буквы текста...
        if i in crypt_dict:  # Если буква есть в словаре...
            cipher.append(crypt_dict[i])  # Добавляем расшифрованную версию.

    return "".join(cipher)  # Соединяем всё вместе и возвращаем оригинальный