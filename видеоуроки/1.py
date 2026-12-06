print("Hello, world!")
print("12")
print(3.14)
print('True')
print(False)
print(["хлеб", "молоко", "яйца"])
print("хлеб", "молоко", "яйца", sep=", ", end=".\t")
print("конец")
print("точно конец")
name = "Илана"
print(name)
age = 23
print(age)
print("Привет, ", name, "!", sep="")
print(f"Привет, {name}!")

price = 149.5
print(f"Цена молока: {price:.2f} руб.")

x = 10
print(f"{x=}")

with open("result.txt", "w", encoding="utf-8") as f:
    print("Первая строка", file=f)
    print("Вторая строка", file=f)

import time
for i in range(5): 
    print(".", end="", flush=True)
    time.sleep(1)
