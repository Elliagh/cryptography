import utils as u

alph = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

def trimetius_crypt(text, word, col):
    
    input = text.upper()
    key = word.upper()
    str = u.del_repeat_in_str(key)
    
    crypt_table = str+alph
    crypt_table = u.del_repeat_in_str(crypt_table)
    cipher = []
    
    for i in range(len(input)):
        for j in range(len(crypt_table)):
            if (input[i] == crypt_table[j]):
                if (j+col < len(crypt_table)):
                    cipher.append(crypt_table[j+col])
                else:
                    cipher.append(crypt_table[j%col])
                break
    
    res = "".join(cipher)
    return res

def trimetius_encrypt(text, word, col):

    input = text.upper()
    key = word.upper()
    str = u.del_repeat_in_str(key)
    
    crypt_table = str+alph
    crypt_table = u.del_repeat_in_str(crypt_table)
    cipher = []

    for i in range(len(input)):
        for j in range(len(crypt_table)):
            if (input[i] == crypt_table[j]):
                if (j-col > 0):
                    cipher.append(crypt_table[j-col])
                else:
                    cipher.append(crypt_table[len(crypt_table)-1-j])

    res = "".join(cipher)
    return res

text = "Пояснимэтотметодшифрованиянапримере"
key = "бандероль"

cp = trimetius_crypt(text, key, 8)
rs = trimetius_encrypt(cp, key, 8)
print(cp, rs)

import utils as u  # Импорт модуля utils как 'u', содержащего вспомогательные функции.

# Определение русской версии алфавита с включением буквы "Ё"
alph = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

"""
    Реализация алгоритма шифрования Триметиуса с использованием ключевого слова.
    
    Параметры:
    text (str): Исходный текст для шифрования.
    word (str): Ключевое слово, влияющее на порядок букв в алфавите.
    col (int): Количество столбцов (шаг сдвига).
    
    Возвращает:
    str: Зашифрованный текст.
"""
def trimetius_crypt(text, word, col):
    
    # Приведение текста и ключевого слова к верхнему регистру
    input = text.upper()
    key = word.upper()
    
    # Удаление повторяющихся символов из ключевого слова
    str = u.del_repeat_in_str(key)
    
    # Конструирование криптографической таблицы путём объединения уникального ключевого слова и алфавита
    crypt_table = str + alph
    crypt_table = u.del_repeat_in_str(crypt_table)
    
    # Начальная инициализация пустого списка для хранения зашифрованных символов
    cipher = []
    
    # Основная логика шифрования:
    for i in range(len(input)):  # Итерация по каждому символу ввода
        for j in range(len(crypt_table)):  # Поиск текущего символа в криптографической таблице
            if (input[i] == crypt_table[j]):  # Когда находим соответствующий символ
                if (j + col < len(crypt_table)):  # Проверка выхода индекса за границу таблицы
                    cipher.append(crypt_table[j + col])  # Простое смещение на кол-во столбцов вперёд
                else:
                    cipher.append(crypt_table[j % col])  # Использование остаточной арифметики для кругового перехода
                break  # Завершаем внутренний цикл после нахождения и обработки символа
                
    # Преобразование списка символов в строку и возврат результата
    res = "".join(cipher)
    return res

"""
    Функция обратного преобразования по алгоритму Триметиуса.    
    Параметры аналогичны функции шифрования.
"""
def trimetius_encrypt(text, word, col):
    
    # Те же подготовительные шаги, что и в функции шифрования
    input = text.upper()
    key = word.upper()
    str = u.del_repeat_in_str(key)
    crypt_table = str + alph
    crypt_table = u.del_repeat_in_str(crypt_table)
    cipher = []
    
    # Логика дешифрации похожа на шифрование, но выполняется обратный сдвиг
    for i in range(len(input)):
        for j in range(len(crypt_table)):
            if (input[i] == crypt_table[j]):
                if (j - col >= 0):  # Проверка условия отрицательного смещения
                    cipher.append(crypt_table[j - col])  # Простое смещение назад
                else:
                    cipher.append(crypt_table[len(crypt_table) - 1 - j])  # Особый случай, если вышло за начало таблицы
                    
    # Возврат строки, составленной из расшифрованных символов
    res = "".join(cipher)
    return res

# Демонстрационный пример использования функций
text = "Пояснимэтотметодшифрованиянапримере"  # Исходный текст
key = "бандероль"  # Ключевое слово

# Шифровка текста
cp = trimetius_crypt(text, key, 8)
# Дешифровка полученного зашифрованного текста
rs = trimetius_encrypt(cp, key, 8)
# Вывод зашифрованного и восстановленного текстов
print(cp, rs)