import random
from abc import ABC


class BasePlayer(ABC):
    def __init__(self) -> None:
        self.profession = random.choice(['warrior', 'doctor'])