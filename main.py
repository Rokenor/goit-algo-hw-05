import timeit

from kmp_search import kmp_search
from rabin_karp_search import rabin_karp_search
from boyer_moore_search import boyer_moore_search

# Функція для читання з файлу
def read_file(filename, encode='utf-8'):
    with open(filename, 'r', encoding=encode) as f:
        return f.read()
    
if __name__ == "__main__":
    # Статті для пошуку
    articles = {
        'article1': read_file('article_1.txt', 'cp1251'),
        'article2': read_file('article_2.txt')
    }

    # Підрядки для пошуку
    patterns = [
        "його позиція",
        "зручний формат"
    ]

    # Список алгоритмів для ітерації
    search_algorithms = [kmp_search, rabin_karp_search, boyer_moore_search]
    
    # Друкуємо заголовок таблиці
    title = f"{'Алгоритм':<20} | {'Стаття':<10} | {'Знайдено':<10} | {'Підрядок':<20} | {'Час виконання, сек'}"
    print(title)
    print("-" * len(title))

    for algorithm in search_algorithms:
        for article_name, article_text in articles.items():
            for pattern in patterns:
                # Виконуємо пошук один раз, щоб отримати кількість результатів
                results = algorithm(article_text, pattern)
                
                # Вимірюємо час виконання за допомогою timeit
                execution_time = timeit.timeit(
                    lambda: algorithm(article_text, pattern), 
                    number=10
                )
                
                # Друкуємо результат
                print(f"{algorithm.__name__:<20} | {article_name:<10} | {len(results):<10} | {pattern:<20} | {execution_time:.6f}")
