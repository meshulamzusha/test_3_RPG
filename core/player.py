import random

from core.base_character import BaseCharacter
from core.base_player import BasePlayer
import game


class Player(BaseCharacter, BasePlayer):
    def __init__(self, name: str) -> None:
        BasePlayer.__init__(self)

        speed = random.randint(5, 10)
        power = random.randint(5, 10)
        armor_rating = random.randint(5, 15)

        BaseCharacter.__init__(self, name, 50, speed, power, armor_rating)

        if self.profession == 'warrior':
            self.power += 2


    def speak(self) -> None:
        print('I will crush you, you ugly monster.')
        print(f"===player status===\n"
              f"profession: {self.profession}\n"
              f"hp: {self.hp}\n"
              f"speed: {self.speed}\n"
              f"power: {self.power}\n"
              f"armor rating: {self.armor_rating}")

    def attack(self, monster) -> None:
        self.speak()
        value = game.Game.roll_dice(20)
        self.speed += value

        if self.speed > monster.armor_rating:
            damage = game.Game.roll_dice(6)
            self.power += damage
            monster.hp -= damage
