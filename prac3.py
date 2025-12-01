def encrypt(text, num_columns):
    text = text.replace(" ", "").upper()  
    rows = len(text) // num_columns + (len(text) % num_columns > 0)  
    
    matrix = [['' for _ in range(num_columns)] for _ in range(rows)]
    
    index = 0
    for row in range(rows):
        for col in range(num_columns):
            if index < len(text):
                matrix[row][col] = text[index]
                index += 1
                
    cipher_text = ''.join([''.join([matrix[i][j] for i in range(rows)]) for j in range(num_columns)])
    return cipher_text

text = "ЕКАТЕРИНБУРГ"
key = 5

enc_text = encrypt(text,key)

print(text)
print(enc_text)

"""
    Функция шифрует текст методом простой замены (интерпретация скитала).
    
    :param text: Исходный текст для шифрования.
    :param num_columns: Число столбцов матрицы шифрования.
    :return: Зашифрованный текст.
"""
def encrypt(text, num_columns):
    
    # Удаляем пробелы и приводим текст к верхнему регистру
    text = text.replace(" ", "").upper()  
    
    # Определяем количество строк в матрице исходя из количества символов и числа столбцов
    rows = len(text) // num_columns + (len(text) % num_columns > 0)  
    
    # Создаем двумерный массив (матрицу) размером rows x num_columns
    matrix = [['' for _ in range(num_columns)] for _ in range(rows)]
    
    # Переменная для отслеживания текущей позиции в тексте
    index = 0
    
    # Заполнение матрицы символами текста построчно слева направо
    for row in range(rows):
        for col in range(num_columns):
            if index < len(text):
                matrix[row][col] = text[index]
                index += 1
                
    # Извлекаем зашифрованный текст, считывая матрицу сверху вниз по столбцам
    cipher_text = ''.join([''.join([matrix[i][j] for i in range(rows)]) for j in range(num_columns)])
    
    return cipher_text

# Пример использования функции
text = "ЕКАТЕРИНБУРГ"  # Исходный текст
key = 5               # Количество столбцов матрицы

# Шифруем текст
enc_text = encrypt(text, key)

# Выводим исходный и зашифрованный текст
print(text)
print(enc_text)