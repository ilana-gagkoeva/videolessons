print("Привет")
import sys
print("Привет", file=sys.stdout)

f = open("hello.txt", "w", encoding="utf-8")
print("Привет, файл!", file=f)
f.close()

import os
print(os.getcwd())

f = open("hello.txt", "r", encoding="utf-8")
text = f.read()
f.close()
print(text)

with open("hello.txt", "w", encoding="utf-8") as f:
    print("Привет, файл!", file=f)

# короткий комментарий в 1 строку
"""
многострочный
комментарий
"""

"""
режимы открытия файла
1. режим "w" (write)
если файл есть, все его старое содержимое удаляется в момент открытия
если файла нет, он создаётся
2. режим "a" (append)
старое содержимое остаётся, новое добавляется в конец
так обычно ведут журналы (логи)
3. режим "r" (read)
это режим по умолчанию. в нем нельзя печатать, только читать
4. режим "x" создает новый файл
"""

import sys
print("Все ок")
print("ошибка!", file=sys.stderr)