def ccoconat(f):
    count = 0
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        result = f(*args, **kwargs)
        print(f"Функція викликана вже {count} раз")
        return result
    return wrapper

@ccoconat
def hi(name):
    print("Привіт, " + name)

hi("Артур")
hi("Светартур")