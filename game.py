import random
import sys

from core.goblin import Goblin
from core.orc import Orc
from core.player import Player


class Game:
    def __init__(self):
        self.monster_types = ['Orc', 'Goblin']
        self.player = Player('bon')
        self.monster = self.choose_random_monster()


    def start(self) -> None:
        decision = self.show_menu()
        if decision == 'e':
            sys.exit()
        elif decision == 'b':
            self.battle(self.player, self.monster)
        else:
            self.start()


    def show_menu(self) -> str:
        decision = input('Enter b to start battle or e to get out.')
        return decision


    def choose_random_monster(self):
        monster_type = random.choice(self.monster_types)

        match monster_type:
            case 'Orc':
                return Orc(monster_type)
            case 'Goblin':
                return Goblin(monster_type)
            case _:
                return None


    def battle(self, player, monster):
        p_value = self.roll_dice(6)
        m_value = self.roll_dice(6)

        player.speed += p_value
        monster.speed += m_value

        if monster.speed > player.speed:
            first_attacker = monster
            second_attacker = player
        else:
            first_attacker = player
            second_attacker = monster

        while second_attacker.hp > 0 and first_attacker.hp > 0:
            first_attacker.attack(second_attacker)
            second_attacker.attack(first_attacker)

    @staticmethod
    def roll_dice(sids):
        return random.randint(0, sids)