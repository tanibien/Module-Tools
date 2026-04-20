# Функция, которая должна удваивать число (a function that should double a number)
def double(value):
    return value * 2

# Функция, которая должна возвращать второй элемент (a function that should return the second element)
def second(value):
    return value[1]

# --- Tests ---

print("--- Test Double ---")
print(f"double(22)   -> {double(22)}")    # 44
print(f"double('22') -> {double('22')}")  # 2222

print("\n--- Test Second ---")
print(f"second('hello') -> {second('hello')}") # e
try:
    print(f"second(22)      -> {second(22)}")  #Error: 'int' object is not subscriptable
except TypeError as e:
    print(f"second(22)      -> Error: {e}")

    # Исправленная версия с подсказками типов (Type Annotations) (Corrected version with type hints)
def double_fixed(value: int) -> int:
    return value * 2