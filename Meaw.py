from dataclasses import dataclass


@dataclass
class Kit:
    name: str
    loudness: float
    def meaw(self):
        print("meaw")
@dataclass
class Alarm:
    time: float

    def pikat(self):
        print("bip-bip")
@dataclass
class AlarmCat(Alarm, Kit):
    def nyam(self):
        print("nyam")
