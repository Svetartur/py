from dataclasses import dataclass


@dataclass
class Goblin:
    name: str
    gold: int
    potions: int
    mood: str

    def steal_gold(self):
        print(f"{self.name} украл 5 золотых монет. Теперь у него {self.gold + 5} золота!")

    def sell_potion(self):
        print(f"{self.name} продаёт зелье за 10 золотых. Не спрашивайте, что внутри.")

    def complain(self):
        print(f"{self.name} говорит: «Я бедный гоблин! У меня всего {self.gold} золота!»")

    def react(self):
        print(f"{self.name} сегодня {self.mood}. Лучше не спорить с ним.")


@dataclass
class Orc:
    name: str
    strength: int
    weapon: str
    anger: int

    def attack(self):
        print(f"{self.name} замахивается оружием: {self.weapon}!")

    def threaten(self):
        print(f"{self.name} говорит: «У меня {self.strength} силы. Отдай золото!»")

    def rage(self):
        print(f"{self.name} злится на {self.anger}/100. Скоро кому-то не поздоровится.")

    def eat(self):
        print(f"{self.name} съел чужой обед. Орки не платят за еду.")

goblin1 = Goblin("Жабс", 20, 5, "подозрительно весёлый")
goblin2 = Goblin("Крыс", 7, 2, "раздражённый")

orc1 = Orc("Громук", 90, "ржавая секира", 80)

goblin1.steal_gold()
goblin1.sell_potion()
goblin1.complain()
goblin1.react()

goblin2.complain()
goblin2.react()

orc1.attack()
orc1.threaten()
orc1.rage()
orc1.eat()