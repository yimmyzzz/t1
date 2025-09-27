import random

class Entrenador:
    def __init__(self, nom=""):
        self.nom = str(nom)

class Pokemon:
    def __init__(self, nom=""):
        self.nom = nom
        self.max_ataque = random.randint(20, 100)
        self.vida_max = random.randint(150, 400)
        self.vida_act = self.vida_max

entrenador1 = None
pokemon1 = None
entrenador2 = None
pokemon2 = None
peleas_ganadas = 0
peleas_perdidas = 0

def crearEntrenadorPokemon(numero):
    if numero == 1:
        nom_ent = input("Ingrese su nombre: ")
        nom_pok = input("nombre de su pokemon: ")
        entrenador1 = Entrenador(nom_ent)
        pokemon1 = Pokemon(nom_pok)
        print(f"=== POKEMON CREADO ===")
        print(f"Entrenador: {entrenador1.nom}")
        print(f"Pokemon: {pokemon1.nom}")
        print(f"Ataque máximo: {pokemon1.max_ataque}")
        print(f"Vida máxima: {pokemon1.vida_max}")
        print(f"Vida actual: {pokemon1.vida_act}")
        return entrenador1, pokemon1
    elif numero == 2:
        nom_ent = input("nombre del rival: ")
        nom_pok = input("nombre del pokemon rival: ")
        entrenador2 = Entrenador(nom_ent)
        pokemon2 = Pokemon(nom_pok)
        print(f"=== POKEMON RIVAL CREADO ===")
        print(f"Entrenador: {entrenador2.nom}")
        print(f"Pokemon: {pokemon2.nom}")
        print(f"Ataque máximo: {pokemon2.max_ataque}")
        print(f"Vida máxima: {pokemon2.vida_max}")
        print(f"Vida actual: {pokemon2.vida_act}")
        return entrenador2, pokemon2

def valorDeAtaque(numero):
    if numero == 1:
        return random.randint(0, pokemon1.max_ataque)
    elif numero == 2:
        return random.randint(0, pokemon2.max_ataque)

def defender(pok_def, val_ataque):
    def_num = random.randint(1, 6)
    
    if def_num == 6:
        val_ataque = 0
        print("ATAQUE BLOQUEADO!!...")
    
    if pok_def == 1:
        pokemon1.vida_act = pokemon1.vida_act - val_ataque
        print(f"=== RESUMEN ATAQUE ===")
        print(f"Pokemon: {pokemon1.nom}")
        print(f"Daño recibido: {val_ataque}")
        print(f"Vida actual: {pokemon1.vida_act}/{pokemon1.vida_max}")
        return pokemon1.vida_act
    elif pok_def == 2:
        pokemon2.vida_act = pokemon2.vida_act - val_ataque
        print(f"=== RESUMEN ATAQUE ===")
        print(f"Pokemon: {pokemon2.nom}")
        print(f"Daño recibido: {val_ataque}")
        print(f"Vida actual: {pokemon2.vida_act}/{pokemon2.vida_max}")
        return pokemon2.vida_act

def recuperar():
    pokemon1.vida_act = pokemon1.vida_max
    print(f"{pokemon1.nom} ha recuperado toda su vida: {pokemon1.vida_act}")

print("=== JUEGO POKEMON ===")
print(" Cree su nombre y pokemon:")
entrenador1, pokemon1 = crearEntrenadorPokemon(1)

while True:
    print("=== MENU PRINCIPAL ===")
    print("P) Pelear")
    print("F) Finalizar juego")
    opcion = input("Elige una opción: ").upper()
    
    if opcion == "P":
        recuperar()
        print("=== CREANDO RIVAL ===")
        entrenador2, pokemon2 = crearEntrenadorPokemon(2)
        
        print(f"=== COMIENZA LA BATALLA ===")
        print(f"{entrenador1.nom} con {pokemon1.nom} VS {entrenador2.nom} con {pokemon2.nom}")
        
        turno = 1
        
        while True:
            if turno == 1:
                print(f"--- TURNO DE {entrenador1.nom} ---")
                input("Presione Enter para atacar...")
                ataque = valorDeAtaque(1)
                print(f"{pokemon1.nom} ataca con {ataque} de daño!")
                vida_rest = defender(2, ataque)
                
                if vida_rest <= 0:
                    print(f"=== ¡VICTORIA! ===")
                    print(f"Ganador: {entrenador1.nom} con {pokemon1.nom}")
                    peleas_ganadas = peleas_ganadas + 1
                    break
                turno = 2
            else:
                print(f"--- TURNO DE {entrenador2.nom} ---")
                input("Presione Enter para continuar...")
                ataque = valorDeAtaque(2)
                print(f"{pokemon2.nom} ataca con {ataque} de daño!")
                vida_rest = defender(1, ataque)
                
                if vida_rest <= 0:
                    print(f"=== ¡DERROTA! ===")
                    print(f"Ganador: {entrenador2.nom} con {pokemon2.nom}")
                    peleas_perdidas = peleas_perdidas + 1
                    break
                turno = 1
                
    elif opcion == "F":
        print("=== ESTADISTICAS FINALES ===")
        print(f"Entrenador: {entrenador1.nom}")
        print(f"Pokemon: {pokemon1.nom}")
        print(f"Ataque máximo: {pokemon1.max_ataque}")
        print(f"Vida máxima: {pokemon1.vida_max}")
        print(f"Peleas ganadas: {peleas_ganadas}")
        print(f"Peleas perdidas: {peleas_perdidas}")
        print("¡Gracias por jugar!")
        break
    else:
        print("Intente nuevamente.")