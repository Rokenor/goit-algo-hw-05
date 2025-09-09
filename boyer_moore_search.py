def boyer_moore_search(text: str, pattern: str) -> list[int]:
    '''Знаходить усі входження підрядка в текст за допомогою алгоритму Боєра-Мура'''

    n = len(text)
    m = len(pattern)
    if m == 0:
        return []

    # Створення таблиці "поганих символів" (bad character table)
    # Словник для підтримки будь-яких символів (включаючи Unicode)
    bad_char = {}
    for i, char in enumerate(pattern):
        bad_char[char] = i

    # Пошук
    s = 0  # зсув підрядка відносно тексту
    found_indices = []
    while s <= n - m:
        j = m - 1
        
        # Порівнюємо символи з кінця до початку
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1

        # Якщо весь підрядок збігся
        if j < 0:
            found_indices.append(s)
            # Зсуваємо, щоб знайти наступні входження
            # Якщо текст закінчився, зсув на 1, інакше - за правилом
            if s + m < n:
                char_after_match = text[s + m]
                s += m - bad_char.get(char_after_match, -1)
            else:
                s += 1
        else:
            # Якщо сталася розбіжність
            bad_char_in_text = text[s + j]
            # Зсув на основі таблиці "поганих символів"
            shift = j - bad_char.get(bad_char_in_text, -1)
            s += max(1, shift)
            
    return found_indices