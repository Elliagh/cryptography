import re

# Константы
ALPHABET = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЫЬЭЮЯ"

def create_matrix(key):
    """
    Создание шифрующей матрицы 5x5 на основе ключа
    """
    key_clean = key.upper().replace('Ё', 'Е').replace('Ъ', 'Ь')
    
    # Удаляем повторяющиеся буквы из ключа
    key_chars = []
    for char in key_clean:
        if char in ALPHABET and char not in key_chars:
            key_chars.append(char)
    
    # Добавляем оставшиеся буквы алфавита
    matrix_chars = key_chars + [char for char in ALPHABET if char not in key_chars]
    
    # Создаем матрицу 5x5
    return [matrix_chars[i*5:(i+1)*5] for i in range(5)]

def find_position(matrix, char):
    """
    Находит позицию символа в матрице
    """
    for i, row in enumerate(matrix):
        for j, matrix_char in enumerate(row):
            if matrix_char == char:
                return i, j
    return None

def preprocess_text(text):
    """
    Предварительная обработка текста
    """
    text_clean = text.upper().replace('Ё', 'Е').replace('Ъ', 'Ь')
    text_clean = re.sub(r'[^А-Я]', '', text_clean)
    
    def process_bigrams(chars, result=None):
        if result is None:
            result = []
        
        if not chars:
            return result
        
        if len(chars) == 1:
            return result + [chars[0] + 'Х']
        
        if chars[0] == chars[1]:
            return process_bigrams(chars[1:], result + [chars[0] + 'Х'])
        else:
            return process_bigrams(chars[2:], result + [chars[0] + chars[1]])
    
    return process_bigrams(list(text_clean))

def encrypt_bigram(matrix, bigram):
    """
    Шифрование одной биграммы
    """
    char1, char2 = bigram[0], bigram[1]
    row1, col1 = find_position(matrix, char1)
    row2, col2 = find_position(matrix, char2)
    
    if row1 == row2:
        # Одна строка - берем правых соседей
        new_char1 = matrix[row1][(col1 + 1) % 5]
        new_char2 = matrix[row2][(col2 + 1) % 5]
    elif col1 == col2:
        # Один столбец - берем нижних соседей
        new_char1 = matrix[(row1 + 1) % 5][col1]
        new_char2 = matrix[(row2 + 1) % 5][col2]
    else:
        # Прямоугольник - меняем столбцы
        new_char1 = matrix[row1][col2]
        new_char2 = matrix[row2][col1]
    
    return new_char1 + new_char2

def decrypt_bigram(matrix, bigram):
    """
    Дешифрование одной биграммы
    """
    char1, char2 = bigram[0], bigram[1]
    row1, col1 = find_position(matrix, char1)
    row2, col2 = find_position(matrix, char2)
    
    if row1 == row2:
        # Одна строка - берем левых соседей
        new_char1 = matrix[row1][(col1 - 1) % 5]
        new_char2 = matrix[row2][(col2 - 1) % 5]
    elif col1 == col2:
        # Один столбец - берем верхних соседей
        new_char1 = matrix[(row1 - 1) % 5][col1]
        new_char2 = matrix[(row2 - 1) % 5][col2]
    else:
        # Прямоугольник - меняем столбцы
        new_char1 = matrix[row1][col2]
        new_char2 = matrix[row2][col1]
    
    return new_char1 + new_char2

def encrypt_text(key, plaintext):
    """
    Шифрование текста
    """
    matrix = create_matrix(key)
    bigrams = preprocess_text(plaintext)
    
    # Применяем шифрование к каждой биграмме
    cipher_bigrams = map(lambda bigram: encrypt_bigram(matrix, bigram), bigrams)
    
    return ''.join(cipher_bigrams)

def decrypt_text(key, ciphertext):
    """
    Дешифрование текста
    """
    if len(ciphertext) % 2 != 0:
        raise ValueError("Шифротекст должен содержать четное количество букв")
    
    matrix = create_matrix(key)
    bigrams = [ciphertext[i:i+2] for i in range(0, len(ciphertext), 2)]
    
    # Применяем дешифрование к каждой биграмме
    plain_bigrams = map(lambda bigram: decrypt_bigram(matrix, bigram), bigrams)
    
    return ''.join(plain_bigrams)

def print_matrix(matrix):
    """
    Вывод шифрующей матрицы
    """
    print("Шифрующая матрица:")
    for row in matrix:
        print(' '.join(row))
    print()

# Функции высшего порядка для работы с шифром
def create_cipher_function(key, operation):
    """
    Создает функцию шифрования/дешифрования для конкретного ключа
    """
    matrix = create_matrix(key)
    
    def cipher_function(text):
        if operation == 'encrypt':
            bigrams = preprocess_text(text)
            result_bigrams = map(lambda b: encrypt_bigram(matrix, b), bigrams)
        elif operation == 'decrypt':
            if len(text) % 2 != 0:
                raise ValueError("Текст должен содержать четное количество букв")
            bigrams = [text[i:i+2] for i in range(0, len(text), 2)]
            result_bigrams = map(lambda b: decrypt_bigram(matrix, b), bigrams)
        else:
            raise ValueError("Операция должна быть 'encrypt' или 'decrypt'")
        
        return ''.join(result_bigrams)
    
    return cipher_function

# Примеры использования
def main():
    # Базовое использование
    key = "ПАРОЛЬ"
    plaintext = "ПРИВЕТМИР"
    
    print("=== Базовое использование ===")
    matrix = create_matrix(key)
    print_matrix(matrix)
    
    print(f"Исходный текст: {plaintext}")
    
    encrypted = encrypt_text(key, plaintext)
    print(f"Зашифрованный текст: {encrypted}")
    
    decrypted = decrypt_text(key, encrypted)
    print(f"Расшифрованный текст: {decrypted}")
    

if __name__ == "__main__":
    main()