def simple_rsa_encrypt(message, p, q):

    # Преобразуем русские буквы в числа (А=1, Б=2, ..., Я=33)
    russian_alphabet = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЫЬЭЮЯ"
    char_to_num = {char: i+1 for i, char in enumerate(russian_alphabet)}
    
    # Вычисляем n и φ(n)
    n = p * q
    phi_n = (p - 1) * (q - 1)
    
    print(f"n = p * q = {p} * {q} = {n}")
    print(f"φ(n) = (p-1)*(q-1) = ({p}-1)*({q}-1) = {phi_n}")
    
    # Выбираем открытую экспоненту e (должна быть взаимно простой с φ(n))
    e = 5  # Простое число, взаимно простое с φ(n)=16
    print(f"e = {e} (взаимно простое с φ(n)={phi_n})")
    
    # Преобразуем сообщение в числа
    numeric_message = []
    for char in message:
        if char in char_to_num:
            numeric_message.append(char_to_num[char])
        else:
            numeric_message.append(0)  # Для символов не из алфавита
    
    print(f"\nСообщение: '{message}'")
    print(f"Числовое представление: {numeric_message}")
    
    # Шифруем: C = M^e mod n
    encrypted_message = []
    for m in numeric_message:
        c = (m ** e) % n
        encrypted_message.append(c)
    
    print(f"Зашифрованное сообщение: {encrypted_message}")
    
    return encrypted_message

if __name__ == "__main__":
    # Параметры из Варианта
    p = 3
    q = 9 
    message = "КРИПТОГРАФИЯ"
    encrypted = simple_rsa_encrypt(message, p, q)