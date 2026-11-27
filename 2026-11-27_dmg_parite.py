def decimal_vers_binaire(n):
    '''
    Renvoie la liste des 8 bits de n (0 <= n < 256).
    Fonction écrite par Thibault
    '''
    if 0<=n<256:
        bits=list(range(8))
        for k in bits:
            b=128/(2**k)
            l=0
            if n>=b:
                l=1
            a=b*l
            bits[k]=l
            n-=a
        return bits
    else:
        raise ValueError('Ce nombre ne rentre pas sur 8 bits')

def binaire_vers_decimal(bits) :
    '''
    Renvoie l'entier correspondant à la liste de 8 bits.
    Fonction écrite par Antoine
    '''
    
    decimal: int = 0
    
    for i, bit in enumerate(reversed(bits)):
        decimal += bit * (2**i)
    
    return decimal

assert decimal_vers_binaire(65) == [0, 1, 0, 0, 0, 0, 0, 1]
assert decimal_vers_binaire(0) == [0, 0, 0, 0, 0, 0, 0, 0]
assert decimal_vers_binaire(255) == [1, 1, 1, 1, 1, 1, 1, 1]
assert binaire_vers_decimal([0, 0, 0, 0, 1, 1, 1, 1]) == 15
assert binaire_vers_decimal(decimal_vers_binaire(200)) == 200

def texte_vers_binaire(texte):
    '''
    Renvoie le message sous forme de liste de listes de bits
    Fonction écrite par Antoine
    '''

    binaire: list[list[int]] = []

    for caractere in texte:
        binaire.append(decimal_vers_binaire(ord(caractere)))

    return binaire

def binaire_vers_texte(message):
    '''
    Renvoie le texte correspondant à la liste de liste de bits
    Fonction écrite par Thibault
    '''
    msg=""
    for l in message:
        msg=str(msg+chr(binaire_vers_decimal(l)))
    return msg

assert texte_vers_binaire('AB') == [[0, 1, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 1, 0]]
assert binaire_vers_texte(texte_vers_binaire("NSI"))=="NSI"

def nombre_de_uns(bits):
    '''
    Compte les 1 dans la liste (avec une boucle)
    Fonction écrite par Thibault
    '''
    c=0
    for l in bits :
        c+=l
    return c

def est_pair(n):
    '''
    Renvoie True si n est pair, False sinon
    Fonction écrite par Antoine
    '''

    if n % 2 == 0: return True
    else: return False

def ajouter_parite(bits):
    '''
    Renvoie une nouvelle liste : bits + [bit de parité]
    Fonction écrite par Thibault
    '''
    bits_avec_parite=bits
    b=1
    if est_pair(nombre_de_uns(bits)):
        b=0
    bits_avec_parite.append(b)
    return bits_avec_parite

def verifier_parite(bits_avec_parite):
    '''
    Renvoie True si le nombre de 1 est pair, False sinon
    Fonction écrite par Antoine
    '''

    if est_pair(nombre_de_uns(bits_avec_parite)):
        return True
    else:
        return False

assert nombre_de_uns([1, 0, 1, 1]) == 3
assert est_pair(4) == True
assert est_pair(7) == False
assert ajouter_parite([0, 1, 0, 0, 0, 0, 0, 1]) == [0, 1, 0, 0, 0, 0, 0, 1, 0]
assert ajouter_parite([0, 1, 0, 0, 0, 0, 1, 1]) == [0, 1, 0, 0, 0, 0, 1, 1, 1]
assert verifier_parite([0, 1, 0, 0, 0, 0, 0, 1, 0]) == True
assert verifier_parite([0, 1, 0, 0, 0, 0, 0, 1, 1]) == False

# BONUS : Code écrit par Thibault
def xor(a: int, b: int) -> int:
    '''Fonction écrite par Antoine'''
    return (a or b) and not (a and b)

def parite_2D(str_bits_avec_parite):
    '''Fonction écrite par Thibault'''
    bits_2D=[]
    for k in range(8):
        v=0
        for l in str_bits_avec_parite:
            v=v+l[k]
        bits_2D.append(int(est_pair(v)))
    str_bits_avec_parite.append(bits_2D)
    return str_bits_avec_parite