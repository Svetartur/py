class Chis:
    def __init__(self, num):
        self.num = num

    def __getitem__(self, a):
        return self.num[a]


s = Chis([2, 2, 2, 2, 2, 5, 5, 4, 3, 2, 12, 2, 2, 2])
print(s[0])