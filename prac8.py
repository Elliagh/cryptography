import re
from itertools import cycle

# Константы
RUSSIAN_ALPHABET = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЫЬЭЮЯ"
ALPHABET_SIZE = len(RUSSIAN_ALPHABET)

def prepare_text(text):
    """Подготовка текста: приведение к верхнему регистру, удаление не-букв"""
    text = text.upper().replace('Ё', 'Е').replace('Ъ', 'Ь')
    return re.sub(r'[^А-Я]', '', text)

def prepare_key(key, text_length):
    """Подготовка ключа: повторение до длины текста"""
    key_clean = prepare_text(key)
    if not key_clean:
        raise ValueError("Ключ не может быть пустым")
    
    # Создаем бесконечный цикл ключа и берем нужное количество символов
    key_cycle = cycle(key_clean)
    return ''.join(next(key_cycle) for _ in range(text_length))

def char_to_index(char):
    """Преобразование символа в числовой индекс"""
    return RUSSIAN_ALPHABET.index(char)

def index_to_char(index):
    """Преобразование индекса в символ"""
    return RUSSIAN_ALPHABET[index % ALPHABET_SIZE]

def vigenere_encrypt(plaintext, key):
    """Шифрование текста методом Виженера"""
    plaintext_clean = prepare_text(plaintext)  # Очищаем исходный текст
    if not plaintext_clean:
        return ""  # Возвращаем пустую строку, если текст пустой после очистки
    
    key_prepared = prepare_key(key, len(plaintext_clean))  # Подготавливаем ключ нужной длины
    
    encrypted_chars = []  # Список для хранения зашифрованных символов
    # Обрабатываем каждый символ текста с соответствующим символом ключа
    for plain_char, key_char in zip(plaintext_clean, key_prepared):
        plain_index = char_to_index(plain_char)  # Индекс символа текста
        key_index = char_to_index(key_char)      # Индекс символа ключа
        # Шифрование: (текст + ключ) mod размер_алфавита
        encrypted_index = (plain_index + key_index) % ALPHABET_SIZE
        encrypted_chars.append(index_to_char(encrypted_index))  # Добавляем зашифрованный символ
    
    return ''.join(encrypted_chars)  # Объединяем символы в строку

def vigenere_decrypt(ciphertext, key):
    """Дешифрование текста методом Виженера"""
    ciphertext_clean = prepare_text(ciphertext)  # Очищаем зашифрованный текст
    if not ciphertext_clean:
        return ""  # Возвращаем пустую строку, если текст пустой после очистки
    
    key_prepared = prepare_key(key, len(ciphertext_clean))  # Подготавливаем ключ нужной длины
    
    decrypted_chars = []  # Список для хранения расшифрованных символов
    # Обрабатываем каждый символ шифротекста с соответствующим символом ключа
    for cipher_char, key_char in zip(ciphertext_clean, key_prepared):
        cipher_index = char_to_index(cipher_char)  # Индекс символа шифротекста
        key_index = char_to_index(key_char)        # Индекс символа ключа
        # Дешифрование: (шифротекст - ключ) mod размер_алфавита
        decrypted_index = (cipher_index - key_index) % ALPHABET_SIZE
        decrypted_chars.append(index_to_char(decrypted_index))  # Добавляем расшифрованный символ
    
    return ''.join(decrypted_chars)  # Объединяем символы в строку

def create_vigenere_table():
    """Создание таблицы Виженера"""
    table = []
    for i in range(ALPHABET_SIZE):
        row = []
        for j in range(ALPHABET_SIZE):
            encrypted_index = (i + j) % ALPHABET_SIZE
            row.append(RUSSIAN_ALPHABET[encrypted_index])
        table.append(row)
    return table

def print_vigenere_table():
    """Печать таблицы Виженера"""
    table = create_vigenere_table()
    print("Таблица Виженера:")
    print("    " + " ".join(RUSSIAN_ALPHABET))
    for i, row in enumerate(table):
        print(f"{RUSSIAN_ALPHABET[i]} | " + " ".join(row))
    print()


def main():
    print("=== Шифр Виженера ===")

    plaintext1 = "ПРИВЕТМИР"
    key1 = "КЛЮЧ"
    
    print("\nПример 1:")
    encrypted1 = vigenere_encrypt(plaintext1, key1)
    decrypted1 = vigenere_decrypt(encrypted1, key1)
    print(f"Исходный: {plaintext1}")
    print(f"Зашифрованный: {encrypted1}")
    print(f"Расшифрованный: {decrypted1}")

    print_vigenere_table()

if __name__ == "__main__":
    main()