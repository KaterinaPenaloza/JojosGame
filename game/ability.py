from abc import ABC, abstractmethod
from dataclasses import dataclass

from game.effect import DamageOverTimeEffect, StunEffect, StatEffect, EvadeEffect

STAT_NAMES_ES = {
    "power": "poder",
    "speed": "velocidad",
    "durability": "durabilidad",
}


@dataclass
class SpecialResult:
    damage: int = 0
    healed: int = 0
    effect_text: str = ""


class Ability(ABC):
    def __init__(self, cooldown):
        self.cooldown = cooldown

    @abstractmethod
    def use(self, user, rival) -> SpecialResult:
        """Aplica el especial de user sobre rival y devuelve qué pasó."""


class DirectDamage(Ability):
    def __init__(self, cooldown, multiplier=1.0, hits=1, ignores_durability=False):
        super().__init__(cooldown)
        self.multiplier = multiplier
        self.hits = hits
        self.ignores_durability = ignores_durability

    def use(self, user, rival):
        total = 0
        for _ in range(self.hits):
            damage = round(user.damage() * self.multiplier)
            if not self.ignores_durability:
                damage = damage - rival.current_durability()
                if damage < 1:
                    damage = 1
            rival.take_damage(damage)
            total = total + damage
        return SpecialResult(damage=total)


class PercentLifeDamage(Ability):
    def __init__(self, cooldown, percent):
        super().__init__(cooldown)
        self.percent = percent

    def use(self, user, rival):
        damage = round(rival.life * self.percent)
        if damage < 1:
            damage = 1
        rival.take_damage(damage)
        return SpecialResult(damage=damage)


class Heal(Ability):
    def __init__(self, cooldown, percent):
        super().__init__(cooldown)
        self.percent = percent

    def use(self, user, rival):
        life_before = user.life
        amount = round(user.max_life * self.percent)
        user.heal(amount)
        healed = user.life - life_before
        return SpecialResult(healed=healed)


class Reflect(Ability):
    def use(self, user, rival):
        damage = user.last_damage_received
        rival.take_damage(damage)
        return SpecialResult(damage=damage)


class DamageOverTime(Ability):
    def __init__(self, cooldown, damage_per_turn, turns, initial_multiplier=0.0):
        super().__init__(cooldown)
        self.damage_per_turn = damage_per_turn
        self.turns = turns
        self.initial_multiplier = initial_multiplier

    def use(self, user, rival):
        initial_damage = 0
        if self.initial_multiplier > 0:
            initial_damage = round(user.damage() * self.initial_multiplier)
            initial_damage = initial_damage - rival.current_durability()
            if initial_damage < 1:
                initial_damage = 1
            rival.take_damage(initial_damage)

        rival.add_effect(DamageOverTimeEffect(self.turns, self.damage_per_turn))
        text = f"{rival.name} sufre {self.damage_per_turn} de daño por turno durante {self.turns} turnos"
        return SpecialResult(damage=initial_damage, effect_text=text)


class Stun(Ability):
    def __init__(self, cooldown, turns):
        super().__init__(cooldown)
        self.turns = turns

    def use(self, user, rival):
        rival.add_effect(StunEffect(self.turns))
        text = f"{rival.name} perderá {self.turns} turnos"
        return SpecialResult(effect_text=text)


class StatModifier(Ability):
    def __init__(self, cooldown, stat_name, amount, turns, on_self):
        super().__init__(cooldown)
        self.stat_name = stat_name
        self.amount = amount
        self.turns = turns
        self.on_self = on_self

    def use(self, user, rival):
        if self.on_self:
            target = user
        else:
            target = rival

        target.add_effect(StatEffect(self.turns, self.stat_name, self.amount))

        stat_es = STAT_NAMES_ES[self.stat_name]
        text = f"{stat_es} de {target.name}: {self.amount:+d}"
        if self.turns is None:
            text = text + " hasta el final del combate"
        else:
            text = text + f" durante {self.turns} turnos"
        return SpecialResult(effect_text=text)


class Evade(Ability):
    def use(self, user, rival):
        user.add_effect(EvadeEffect())
        text = f"{user.name} evadirá el próximo ataque"
        return SpecialResult(effect_text=text)