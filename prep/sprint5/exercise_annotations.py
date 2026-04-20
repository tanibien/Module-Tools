# Функция принимает целое число (int) и возвращает целое число (int) (The function takes an integer and returns an integer)
def double(value: int) -> int:
    return value * 2

# Функция принимает строку (str) и возвращает строку (str) (The function takes a string and returns a string)
def greet(name: str) -> str:
    return "Hello, " + name

# Функция принимает список (list) и возвращает любой тип (он выберет сам) (The function takes a list and returns any type (it will choose itself))
def get_second_element(items: list):
    return items[1]

# --- Let's launch ---
print(double(10))        #20
print(greet("Python"))   #Hello, Python
