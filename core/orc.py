import random

from core.base_character import BaseCharacter
from core.base_monster import BaseMonster
import game


class Orc(BaseCharacter, BaseMonster):
    def __init__(self, monster_type: str) -> None:
        BaseMonster.__init__(self, monster_type)

        speed = random.randint(0, 5)
        power = random.randint(10, 15)
        armor_rating = random.randint(2, 8)

        BaseCharacter.__init__(self, 'Orc', 50, speed, power, armor_rating)

    def speak(self) -> None:
        print(f"I'm {self.name} You'll regret starting with me, you inferior human being.")
        print(f"==={self.name} status===\n"
              f"hp: {self.hp}\n"
              f"speed: {self.speed}\n"
              f"power: {self.power}\n"
              f"armor rating: {self.armor_rating}")


    def attack(self, player) -> None:
        self.speak()
        value = game.Game.roll_dice(20)
        self.speed += value

        if self.speed > player.armor_rating:
            damage = game.Game.roll_dice(6)

            match self.weapon:
                case 'knife':
                    damage *= 0.5
                case 'axe':
                    damage *= 1.5

            self.power += damage
            player.hp -= damage