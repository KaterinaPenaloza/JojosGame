class Effect:
    def __init__(self, turns):
        self.turns_left = turns

    def pass_turn(self):
        if self.turns_left is not None:
            self.turns_left = self.turns_left - 1

    def is_over(self):
        if self.turns_left is None:
            return False
        return self.turns_left <= 0

    def damage_per_turn(self):
        return 0

    def skips_turn(self):
        return False

    def evades_attack(self):
        return False

    def stat_change(self, stat_name):
        return 0


class DamageOverTimeEffect(Effect):
    def __init__(self, turns, damage):
        super().__init__(turns)
        self.damage = damage

    def damage_per_turn(self):
        return self.damage


class StunEffect(Effect):
    def skips_turn(self):
        return True


class StatEffect(Effect):
    def __init__(self, turns, stat_name, amount):
        super().__init__(turns)
        self.stat_name = stat_name
        self.amount = amount

    def stat_change(self, stat_name):
        if stat_name == self.stat_name:
            return self.amount
        return 0


class EvadeEffect(Effect):
    def __init__(self):
        super().__init__(None)

    def evades_attack(self):
        return True