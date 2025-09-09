def rabin_karp_search(text: str, pattern: str, q: int = 101) -> list[int]:
    '''Знаходить усі входження підрядка в текст за допомогою алгоритму Рабіна-Карпа'''

    n = len(text)
    m = len(pattern)
    if m == 0:
        return []
    if m > n:
        return []
        
    d = 256
    p_hash = 0 
    t_hash = 0 
    h = 1
    found_indices = []

    # Обчислення h = (d^(m-1)) % q
    for _ in range(m - 1):
        h = (h * d) % q

    # Обчислення початкових хешів для підрядка та першого вікна тексту
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q

    # Прохід по тексту
    for i in range(n - m + 1):
        # Якщо хеші збігаються, перевіряємо символи
        if p_hash == t_hash:
            if text[i:i+m] == pattern:
                found_indices.append(i)

        # Обчислення хешу для наступного вікна (rolling hash)
        if i < n - m:
            t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % q
            # Переконуємось, що хеш не від'ємний
            if t_hash < 0:
                t_hash = t_hash + q
                
    return found_indices