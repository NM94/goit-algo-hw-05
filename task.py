from typing import Callable
import timeit

def kmp_search(text: str, pattern: str) -> bool:
    m = len(pattern)
    lps = [0] * m
    length = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    n = len(text)
    i = j = 0
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == m:
                return True   
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return False


def boyer_moore_search(text: str, pattern: str) -> bool:
    m = len(pattern)
    n = len(text)
    if m == 0:
        return True

    bad_char = {ch: i for i, ch in enumerate(pattern)}

    s = 0  
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1
        if j < 0:
            return True
        s += max(1, j - bad_char.get(text[s + j], -1))
    return False


def rabin_karp_search(text: str, pattern: str) -> bool:
    m = len(pattern)
    n = len(text)
    if m == 0:
        return True

    base = 256
    prime = 101  
    pat_hash = 0
    txt_hash = 0
    h = 1

   
    for _ in range(m - 1):
        h = (h * base) % prime

    for i in range(m):
        pat_hash = (base * pat_hash + ord(pattern[i])) % prime
        txt_hash = (base * txt_hash + ord(text[i])) % prime

    for i in range(n - m + 1):
        if pat_hash == txt_hash:
            if text[i:i + m] == pattern:
                return True
        if i < n - m:
            txt_hash = (base * (txt_hash - ord(text[i]) * h) + ord(text[i + m])) % prime
            if txt_hash < 0:
                txt_hash += prime
    return False


def read_file(filename):
    with open(filename, "r", encoding="cp1251") as f:
        return f.read()
    

def benchmark(func: Callable, text: str, pattern: str, number: int = 10) -> str:
    total_time = timeit.timeit(lambda: func(text, pattern), number=number)
    avg_time = total_time / number
    result = func(text, pattern)
    return f"| `{pattern}` | `{func.__name__}` | {number} | {avg_time} | {result} |"

text1 = read_file("article_1.txt")
text2 = read_file("article_2.txt")
real_pattern = "Ключові слова"
fake_pattern = "Веселий ведмідь"

algorithms = [kmp_search, boyer_moore_search, rabin_karp_search]
patterns = [real_pattern, fake_pattern]
text = [text1, text2]


header = "| Шаблон            | Алгоритм     | Повторів | Середній час (сек) | Знайдено |\n" \

rows = []
for pat in patterns:
    for algo in algorithms:
        for txt in text:
         rows.append(benchmark(algo, txt, pat, number=10))

markdown = header + "\n".join(rows)

print(markdown)
