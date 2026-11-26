def decimal_vers_binaire(n: int) -> list[int]:
    '''Renvoie la liste des 8 bits de n (0 <= n < 256).'''

    if not 0 <= n < 256:
        raise ValueError('Ce nombre ne rentre pas sur 8 bits')
    
    bits: list[int] = []

    while n != 0:
        bits.append(n % 2)
        n = n // 2

    while len(bits) < 8:
        bits.append(0)

    bits.reverse()
    return bits

assert decimal_vers_binaire(65) == [0, 1, 0, 0, 0, 0, 0, 1]
assert decimal_vers_binaire(0) == [0, 0, 0, 0, 0, 0, 0, 0]
assert decimal_vers_binaire(255) == [1, 1, 1, 1, 1, 1, 1, 1]

def binaire_vers_decimal(bits: list[int]) -> int:
    '''Renvoie l'entier correspondant à la liste de 8 bits.'''
    
    decimal: int = 0
    
    for i, bit in enumerate(reversed(bits)):
        decimal += bit * (2**i)
    
    return decimal

assert binaire_vers_decimal([0, 0, 0, 0, 1, 1, 1, 1]) == 15
assert binaire_vers_decimal(decimal_vers_binaire(200)) == 200

def texte_vers_binaire(texte: str) -> list[list[int]]:
    '''Renvoie le message sous forme de liste de listes de bits'''

    binaire: list[list[int]] = []

    for caractere in texte:
        binaire.append(decimal_vers_binaire(ord(caractere)))

    return binaire

assert texte_vers_binaire('AB') == [[0, 1, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 1, 0]]

def binaire_vers_texte(message: list[list[int]]) -> str:
    '''Renvoie le texte correspondant à la liste de liste de bits'''

    texte: str = ''
    for bit in message:
        caractere = binaire_vers_decimal(bit)
        texte+=chr(caractere)

    return texte

def nombre_de_uns(bits: list[int]) -> int:
    '''Compte les 1 dans la liste (avec une boucle)'''
    
    nombre: int = 0
    
    for bit in bits:
        if bit == 1: nombre+=1
    
    return nombre

assert nombre_de_uns([1, 0, 1, 1]) == 3

def est_pair(n: int) -> bool:
    '''Renvoie True si n est pair, False sinon'''

    if n % 2 == 0: return True
    else: return False

assert est_pair(4) == True
assert est_pair(7) == False

def ajouter_parite(bits: list[int]) -> list[int]:
    if est_pair(nombre_de_uns(bits)):
        bits.append(0)
    else:
        bits.append(1)

    return bits

assert ajouter_parite([0, 1, 0, 0, 0, 0, 0, 1]) == [0, 1, 0, 0, 0, 0, 0, 1, 0]
assert ajouter_parite([0, 1, 0, 0, 0, 0, 1, 1]) == [0, 1, 0, 0, 0, 0, 1, 1, 1]

def verifier_parite(bits_avec_parite: list[int]) -> bool:
    '''Renvoie True si le nombre de 1 est pair, False sinon'''

    if est_pair(nombre_de_uns(bits_avec_parite)):
        return True
    else:
        return False

assert verifier_parite([0, 1, 0, 0, 0, 0, 0, 1, 0]) == True
assert verifier_parite([0, 1, 0, 0, 0, 0, 0, 1, 1]) == False

# BONUS
def xor(a: int, b: int) -> int:
    '''Renvoie 1 si a et b on des valeurs différentes et 0 si ils on des valeurs identiques, uniquement avec and, or et not'''
    return (a or b) and not (a and b)