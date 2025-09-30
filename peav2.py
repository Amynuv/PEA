import os
import random


with open("text.txt", "r", encoding="utf-8") as f:
    text = f.read()



def increment_list(numbers_str,nbr):
    numbers = [int(x) for x in numbers_str.split(',')]
    incremented = [str(n + nbr) for n in numbers]
    return ','.join(incremented)


def shift_left(s, n):    
    lst = s.split(',')
    n = n % len(lst)
    shifted = lst[n:] + lst[:n]
    return ','.join(shifted)

#print(shift_left("1,2,3,4", 1))  # décale d'1 vers la gauche → "2,3,4,1"
#print(shift_left("1,2,3,4", 2))  # décale de 2 vers la gauche → "3,4,1,2"

def shift_right(s, n):
    lst = s.split(',')
    n = n % len(lst)
    shifted = lst[-n:] + lst[:-n]
    return ','.join(shifted)

#print(shift_right("2,3,4,1", 1))  # retourne "1,2,3,4"
#print(shift_right("3,4,1,2", 2))  # retourne "1,2,3,4"





def key_to_seed(key):
    seed = 0
    for i, c in enumerate(key):
        seed = (seed*31+(ord(c)^(i*17))) % (2**32)


    return seed

#seed_number = key_to_seed(clee)



def generate_random_sbox(seed):
    random.seed(seed)
    values = list(range(256))
    random.shuffle(values)
    

    sbox = {i: values[i] for i in range(256)}
    return sbox

def invert_sbox(sbox):
    return {v: k for k, v in sbox.items()}


def derive_round_key(keyint, i, base_seed):
    key_list = [int(x) for x in keyint.split(',')]
    new_key = []
    for j, k in enumerate(key_list):
        val = (k ^ ((i+1)*(j+3) + base_seed) ^ ((k << (i % 5)) & 0xFF)) % 256
        new_key.append(str(val))
    return ','.join(new_key)



#sbox = generate_random_sbox(seed_number)
#inv_sbox = invert_sbox(sbox)

#print("Extrait S-box :", dict(list(sbox.items())[:10]))


#inv_sbox = {v: k for k, v in sbox.items()}


def list_to_substituted_list(num_list_str, sbox):
    result = []
    for n in num_list_str.split(','):
        val = int(n)
        if val in sbox:
            result.append(str(sbox[val]))
        else:
            result.append(str(val))
    return ','.join(result)




def substituted_list_to_list(sub_list_str, inv_sbox):
    result = []
    for n in sub_list_str.split(','):
        val = int(n)
        if val in inv_sbox:
            result.append(str(inv_sbox[val]))
        else:
            result.append(str(val))
    return ','.join(result)




def cute_hash(numbers_str, size=8):
    #vraiment très cute uwu
    numbers = [int(x) for x in numbers_str.split(',')]
    hash_value = 0
    for num in numbers:
        hash_value = (hash_value * 31 + num) % (10**9 + 7)
    ret = []
    base = 256
    temp = hash_value
    for _ in range(size):
        ret.append(str(temp % base))
        temp = temp // base

    return ','.join(ret)









def text_to_int_list(text):
    return ','.join(str(ord(c)) for c in text)
    #text -> liste nombres séparés par une virgule (lnv)  (exemple 7,20,0,6,21)

def int_list_to_text(s):
    return ''.join(chr(int(x)) for x in s.split(','))
    # lnv -> text



def xor_operation_text(text, clee):
    ret = []
    for i in range(len(text)):
        ret.append(str(ord(text[i]) ^ ord(clee[i])))
    return ','.join(ret)
#retourne une lnv

def xor_operation_lnv(list1_str, list2_str):
    list1 = [int(x) for x in list1_str.split(',')]
    list2 = [int(x) for x in list2_str.split(',')]
    

    length = min(len(list1), len(list2))
    ret = []
    for i in range(length):
        ret.append(str(list1[i] ^ list2[i]))
        
    return ','.join(ret)

#retourne une lnv et prend 2 lnv


#print(xor_operation_text("salut", "tulsa"))








def encrypt_pea(text, clee, tours = 15):
    #print(text,clee)
    
    #cree la clee longue
    ratio = len(text)//len(clee)
    if ratio == 0:
        ratio=1
    clee_long = clee*(ratio+1)
    #############################
    keyint = text_to_int_list(clee_long) #la tranforme en nombres
    textl = text_to_int_list(text)  #transforme le text en nombres


    for i in range(tours):
        seed = key_to_seed(clee_long) ^ (i * 997) 
        key_i = derive_round_key(keyint, i, seed)
        textl = xor_operation_lnv(key_i,textl)    #xor la clee unique au text
        sb = generate_random_sbox(key_to_seed(key_i)+i%len(clee))   #genere une sbox 
        inv_sbox = {v: k for k, v in sb.items()}   #genere l'inverse de la sbox
        textl = list_to_substituted_list(textl,sb)   #substitue dans la sbox
        textl = shift_left(textl,i%len(clee_long))    #shift l'emplacement de la liste
    
    
    

    
    
    


    resultat = textl  
    return resultat

def decrypt_pea(nombres, clee, tours=15):
    estimated_length = len(nombres.split(','))
    
    ratio = estimated_length // len(clee)
    if ratio == 0:
        ratio = 1
    clee_long = clee * (ratio + 1)
    
    keyint = text_to_int_list(clee_long)

    textl = nombres  
    
    

    for i in reversed(range(tours)):

        seed = key_to_seed(clee_long) ^ (i * 997) 
        key_i = derive_round_key(keyint, i, seed)

        sb = generate_random_sbox(key_to_seed(key_i) + i%len(clee))
        inv_sbox = {v: k for k, v in sb.items()}  
        textl = shift_right(textl, i%len(clee_long))
        textl = substituted_list_to_list(textl, inv_sbox)
        textl = xor_operation_lnv(key_i, textl)

      #substitue dans la sbox
    




    resultat = int_list_to_text(textl)
    return resultat

#resultat = encrypt_pea(text, clee)


print(encrypt_pea("salut, message de test 1212","salut"))
print(decrypt_pea("152,38,169,21,110,29,96,180,255,103,219,41,252,31,208,182,73,252,202,46,131,246,165,10,49,209,158","salut"))




clee = "ma_clee_tres_secrete"
#resultat = decrypt_pea(text, clee)

#with open("text.txt", "w", encoding="utf-8") as f:
    #f.write(resultat)
