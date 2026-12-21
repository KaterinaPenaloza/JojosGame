import random

from game.character import Character, Team
from game.combat import Combat

class Menu:
    def run(self):
        while True:
            print("***** JoJo's Bizarre Adventure: Vento Aureo The Game *****")
            print("1. Empezar nueva partida")
            print("2. Salir")
            option = input("Opción: \n")
            match option:
                case "1":
                    self.play()
                case "2":
                    print("Hasta luego")
                    break
                case _:
                    print("Opción inválida")

    def play(self):
        p1, p2 = self.choose_characters()
        combat = Combat(p1, p2)

        while not combat.game_over():
            print(f"\n{p1.name}: {p1.life} | {p2.name}: {p2.life}")
            print(f"Turno de {combat.attacker.name}")

            effect_damage = combat.start_turn()
            if effect_damage > 0:
                print(f"{combat.attacker.name} sufre {effect_damage} de daño por efectos activos")

            if combat.game_over():
                break

            if combat.attacker_is_stunned():
                print(f"{combat.attacker.name} está aturdido y pierde su turno")
                combat.skip_turn()
            else:
                self.play_action(combat, p2)

        print(f"\nGanó {combat.winner()}")

    def play_action(self, combat, enemy):
        turn_done = False
        while not turn_done:
            if combat.attacker is enemy:
                action = self.enemy_action(enemy)
            else:
                action = self.ask_action(combat.attacker)

            if action == "1":
                attacker, defender, result = combat.execute_turn()
                self.show_attack(attacker, defender, result)
                turn_done = True
            elif action == "2" and combat.attacker.stand.ability is not None:
                if combat.attacker.can_use_special():
                    stand = combat.attacker.stand
                    attacker, defender, result = combat.execute_special()
                    self.show_special(attacker, stand.name, stand.phrase, result)
                    turn_done = True
                else:
                    print(f"El especial estará disponible en {combat.attacker.special_cooldown} turnos")
            elif action == "3":
                combat.surrender()
                turn_done = True
            else:
                print("Acción inválida")

    @staticmethod
    def ask_action(character):
        print("1. Atacar")
        if character.stand.ability is not None:
            if character.can_use_special():
                print("2. Ataque Especial (disponible)")
            else:
                print(f"2. Ataque Especial (disponible en {character.special_cooldown} turnos)")
        print("3. Rendirse")
        return input("Acción: ")

    @staticmethod
    def enemy_action(character):
        if not character.can_use_special():
            return "1"

        random_num = random.randint(1, 2)
        if random_num == 1:
            return "2"
        else:
            return "1"

    @staticmethod
    def show_attack(attacker, defender, result):
        print(f"{attacker} ataca a {defender} y hace {result.base_damage} de daño")
        if result.imprecise:
            print(f"El ataque de {attacker} es impreciso y el daño baja a {result.damage_after_precision}")
        if result.reacted:
            print(f"{defender} se defiende y el daño baja a {result.damage_after_reaction}")
        absorbed = result.damage_after_reaction - result.final_damage
        print(f"La durabilidad de {defender} absorbe {absorbed}")
        print(f"Daño final: {result.final_damage}")

    @staticmethod
    # 50% de usar el especial el enemigo en cada turno disponible
    def show_special(attacker, stand_name, phrase, result):
        print(f"\n{phrase}")
        if result.healed > 0:
            print(f"{stand_name} usa ataque especial, {attacker} se cura {result.healed} puntos")
        else:
            print(f"{stand_name} usa ataque especial, hace {result.damage} de daño")

    @staticmethod
    def choose_from(options, equipo):
        print(f"Elija {equipo}:")
        print(0, "random")
        for number, c in enumerate(options, start=1):
            print(number, c)

        while True:
            text = input("Opción: ").strip()
            if text.isdecimal() and 0 <= int(text) <= len(options):
                break
            print("Opción inválida, intente de nuevo.")

        number = int(text)
        chosen = random.choice(options) if number == 0 else options[number - 1]
        print(f"{chosen.name} elegido\n")
        return chosen

    @staticmethod
    def choose_characters():
        characters = Character.create_characters()
        bucciarati_team = [c for c in characters if c.team == Team.BUCCIARATI]
        squadra = [c for c in characters if c.team == Team.LA_SQUADRA]

        p1 = Menu.choose_from(bucciarati_team, "su personaje")
        p2 = Menu.choose_from(squadra, "su contrincante")
        return p1, p2