import random
from abc import ABC


class BaseMonster(ABC):
    def __init__(self, monster_type: str) -> None:
        self.monster_type = monster_type
        self.weapon = random.choice(['knife', 'sword', 'axe'])
