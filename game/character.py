from enum import Enum
from random import randint
from game.stand import *
from dataclasses import dataclass
from game.errors import SpecialNotAvailableError

INITIAL_SPECIAL_COOLDOWN = 3

class Team(Enum):
    BUCCIARATI = "Team Bucciarati"
    LA_SQUADRA = "La Squadra Esecuzioni"

@dataclass
class AttackResult:
    base_damage: int
    imprecise: bool
    damage_after_precision: int
    reacted: bool
    damage_after_reaction: int
    final_damage: int
    evaded: bool = False

class Character:
    def __init__(self, name, team, stand):
        self.name = name
        self.team = team
        self.stand = stand
        self.max_life = 100
        self._life = self.max_life
        self.special_cooldown = INITIAL_SPECIAL_COOLDOWN
        self.last_damage_received = 0
        self.effects = []

    def __str__(self):
        return f"{self.name} ({self.stand})"

    @property
    def life(self):
        return self._life

    @life.setter
    def life(self, value):
        if value < 0:
            self._life = 0
        elif value > self.max_life:
            self._life = self.max_life
        else:
            self._life = value

    def take_damage(self, damage):
        if self.is_alive():
            self.last_damage_received = damage
            self.life -= damage

    def heal(self, amount):
        if self.is_alive() and amount > 0:
            self.life += amount

    def is_alive(self):
        return self.life > 0

    def damage(self):
        """ Daño hecho por el personaje: es proporcional del poder del stand + un random entre 0 y 3
        y multiplicado por la proporcion de la vida que le quede
        mientras más debil menos daño hace, pero sin bajar de la mitad del daño que tiene"""
        life_prop = self.life / self.max_life
        base_damage = round((self.current_power() + randint(0, 5))*2 * (0.5 + 0.5 * life_prop))
        return base_damage

    def attack(self, rival):
        base_damage = self.damage()

        if rival.consume_evade():
            return AttackResult(base_damage, False, base_damage, False, base_damage, 0, True)

        imprecise = self.is_imprecise()
        after_precision = base_damage
        if imprecise:
            after_precision = round(base_damage * 0.8)

        reacted = rival.defends()
        after_reaction = after_precision
        if reacted:
            after_reaction = round(after_precision * 0.7)

        final_damage = after_reaction - rival.current_durability()
        if final_damage < 1:
            final_damage = 1

        rival.take_damage(final_damage)
        return AttackResult(base_damage, imprecise, after_precision,
                            reacted, after_reaction, final_damage)

    def defends(self):
        chance = self.current_speed() * 10
        roll = randint(1, 100)
        return roll <= chance

    def is_imprecise(self):
        chance = (5 - self.stand.precision) * 10
        return randint(1, 100) <= chance

    def can_use_special(self):
        return self.stand.ability is not None and self.special_cooldown == 0

    def use_special(self, rival):
        if not self.can_use_special():
            raise SpecialNotAvailableError(f"{self.name} no puede usar el especial todavía")
        result = self.stand.ability.use(self, rival)
        self.special_cooldown = self.stand.ability.cooldown
        return result

    def add_effect(self, effect):
        self.effects.append(effect)

    def effect_bonus(self, stat_name):
        total = 0
        for effect in self.effects:
            total = total + effect.stat_change(stat_name)
        return total

    def stat_with_effects(self, base_value, stat_name):
        value = base_value + self.effect_bonus(stat_name)
        if value < 0:
            value = 0
        return value

    def current_power(self):
        return self.stat_with_effects(self.stand.power, "power")

    def current_speed(self):
        return self.stat_with_effects(self.stand.speed, "speed")

    def current_durability(self):
        return self.stat_with_effects(self.stand.durability, "durability")

    def start_turn(self):
        total = 0
        for effect in self.effects:
            total = total + effect.damage_per_turn()
        if total > 0:
            self.life = self.life - total
        return total

    def is_stunned(self):
        for effect in self.effects:
            if effect.skips_turn():
                return True
        return False

    def consume_evade(self):
        for effect in self.effects:
            if effect.evades_attack():
                self.effects.remove(effect)
                return True
        return False

    def tick_effects(self):
        remaining = []
        for effect in self.effects:
            effect.pass_turn()
            if not effect.is_over():
                remaining.append(effect)
        self.effects = remaining

    def end_turn(self):
        if self.special_cooldown > 0:
            self.special_cooldown -= 1

    @classmethod
    def create_characters(cls):
        return [
            Character("Bruno Bucciarati", Team.BUCCIARATI, sticky_fingers),
            Character("Giorno Giovanna", Team.BUCCIARATI, gold_experience),
            Character("Guido Mista", Team.BUCCIARATI, sex_pistols),
            Character("Narancia Ghirga", Team.BUCCIARATI, aerosmith),
            Character("Pannacotta Fugo", Team.BUCCIARATI, purple_haze),
            Character("Leone Abbacchio", Team.BUCCIARATI, moody_blues),
            Character("Trish Una", Team.BUCCIARATI, spice_girl),
            Character("Risotto Nero", Team.LA_SQUADRA, metallica),
            Character("Formaggio", Team.LA_SQUADRA, little_feet),
            Character("Illuso", Team.LA_SQUADRA, man_in_the_mirror),
            Character("Prosciutto", Team.LA_SQUADRA, grateful_death),
            Character("Pesci", Team.LA_SQUADRA, beach_boy),
            Character("Melone", Team.LA_SQUADRA, baby_face),
            Character("Ghiaccio", Team.LA_SQUADRA, white_album),
        ]