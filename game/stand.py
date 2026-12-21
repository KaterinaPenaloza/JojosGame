from enum import Enum
from game.ability import *

class StandType(Enum):
    CLOSE_RANGE = "close range"
    LONG_RANGE = "long range"

class Stand:
    def __init__(self, stand_name, stand_type, stand_power, stand_speed, stand_range, stand_durability, stand_precision, stand_potential,
                 ability=None, phrase=None):
        # Atributos de instancia
        self.name = stand_name
        self.type = stand_type
        self.power = stand_power
        self.speed = stand_speed
        self.range = stand_range
        self.durability = stand_durability
        self.precision = stand_precision
        self.potential = stand_potential
        self.ability = ability
        self.phrase = phrase if phrase else stand_name.capitalize()

    def __str__(self):
        return f"{self.name}"

# Team Bucciarati
sticky_fingers = Stand("Sticky Fingers", StandType.CLOSE_RANGE, 5, 5, 3, 2, 3, 2,
                       DirectDamage(4, 1.5, ignores_durability=True), "ARIARIARI   ¡Arrivederci!")
gold_experience = Stand("Gold Experience", StandType.CLOSE_RANGE, 3, 5, 3, 2, 3, 5,
                        Heal(5, 0.25), phrase="MUDAMUDAMUDA MUDAAA")
sex_pistols = Stand("Sex Pistols", StandType.LONG_RANGE, 1, 3, 4, 5, 5, 4,
                    DirectDamage(4, 1.5), phrase="PASSPASSPASS    ¡Yee-haw!")
aerosmith = Stand("Aerosmith", StandType.LONG_RANGE, 4, 4, 4, 3, 1, 3,
                  DirectDamage(4, 1.0, hits=2), "VOLAVOLAVOLA   ¡Volare via!")
moody_blues = Stand("Moody Blues", StandType.CLOSE_RANGE, 3, 3, 5, 5, 3, 3,
                    Reflect(3), phrase="MOODYYY BLUEEES ☎️📞")
purple_haze = Stand("Purple Haze", StandType.CLOSE_RANGE, 5, 4, 3, 1, 1, 4,
                    DamageOverTime(4, 4, 3), phrase="UBAAASHAAA")
spice_girl = Stand("Spice Girl", StandType.CLOSE_RANGE,5,5,3,4,2,3,
                   StatModifier(3, "durability", -2, 3, False), phrase="WAAANAAABEEEE")

# La Squadra Esecuzioni
metallica = Stand("Metallica", StandType.CLOSE_RANGE,3,3,3,5,3,3,
                  DamageOverTime(4, 2, 2, 1.2), phrase="LOAAAD")
little_feet = Stand("Little Feet", StandType.CLOSE_RANGE,2,4,1,5,2,3,
                    StatModifier(4, "power", -2, 3, False))
man_in_the_mirror = Stand("Man in the Mirror", StandType.CLOSE_RANGE,3,3,4,2,3,1,
                          Evade(3))
grateful_death = Stand("Grateful Death", StandType.CLOSE_RANGE,4,1,4,5,1,3,
                       StatModifier(4, "speed", -2, 3, False))
beach_boy = Stand("Beach Boy", StandType.LONG_RANGE,3,4,4,3,3,5,
                  DirectDamage(4, 1.0, ignores_durability=True))
baby_face = Stand("Baby Face", StandType.LONG_RANGE,5,4,5,5,1,1,
                  StatModifier(5, "power", 1, None, True)) # aqui la idea era subir todos los stats si
white_album = Stand("White Album", StandType.CLOSE_RANGE,5,3,3,5,1,1,
                    Stun(4, 2))