def info(lst):
    return max(lst), min(lst), sum(lst), sum(lst) / len(lst), len(lst)

rates = [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 6, 5, 5, 4, 3, 12, 12, 12, 12, 12]

rita = (rates)
print("Оцінки з ASP.NET:",info(rita))

person = {
    "name": "Oleksandr",
    "age": 25,
    "address": {
        "city": "Odesa",
        "country": "Ukraine",
        "street": "Korolyova, 85B kv 31"
    },
    "weight": 89.250,
    "height": 1.77,
    "phone_number": "+1 555 555 555",
    "email": "sunmeatrich@gmail.com",
    "social_links": ["t.me/sunmeat", "tiktok.com/oleksandr"]
}

print(person)

print(person["name"])

seeds = {"apple", "sunflowers", "apricot", "melon", "melon"}
print(seeds)

fruits = {"apple", "banana", "orange", "mango"}
print(fruits)

animals = {"cat", "dog", "mouse", "pig"}
print(animals)

print(len(animals))
print(seeds & fruits)  # intersection
print(seeds | fruits)
print(seeds ^ fruits)

a = 10
b = 20
a,b = b,a
print(a, " ", b)

def info(lst):
    return max(lst), min(lst), sum(lst), sum(lst) / len(lst), len(lst)

l = [1,2,3,4,5,6]
print(info(l)[0]) # max
print(info(l)[1]) # min

def info(lst):
    return max(lst), min(lst), sum(lst), sum(lst) / len(lst), len(lst)

l = [1,2,3,4,5,6]
print(info(l))

def avg(lst):
    return sum(lst) / len(lst)

l = [1,2,3,4,5,6]
print(avg(l))

kor = (1, 2, 3)
a, b, c = kor
print(a, b, c)  # 1 2 3
print(a)  # 1
print(b)  # 2

