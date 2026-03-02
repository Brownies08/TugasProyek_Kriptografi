import numpy as np

# a) Vigenere Cipher
def vigenere_cipher(text, key, mode='encrypt'):
    result = []
    key = "".join([c for c in key.upper() if c.isalpha()])
    if not key: key = "A"
    text = text.upper()
    key_idx = 0
    
    for char in text:
        if char.isalpha():
            shift = ord(key[key_idx % len(key)]) - 65
            if mode == 'decrypt':
                shift = -shift
            new_char = chr(((ord(char) - 65 + shift) % 26) + 65)
            result.append(new_char)
            key_idx += 1
        else:
            result.append(char)
    return "".join(result)

# b) Affine Cipher
def mod_inverse(a, m):
    for x in range(1, m):
        if (((a % m) * (x % m)) % m == 1):
            return x
    return -1

def affine_cipher(text, a, b, mode='encrypt'):
    result = []
    text = text.upper()
    if mode == 'decrypt':
        a_inv = mod_inverse(a, 26)
        if a_inv == -1: return "Error: Nilai 'a' tidak memiliki invers modulo 26. Pilih angka ganjil selain 13."
    
    for char in text:
        if char.isalpha():
            x = ord(char) - 65
            if mode == 'encrypt':
                new_char = chr(((a * x + b) % 26) + 65)
            else:
                new_char = chr(((a_inv * (x - b)) % 26) + 65)
            result.append(new_char)
        else:
            result.append(char)
    return "".join(result)

# c) Playfair Cipher (Matriks 5x5)
def generate_playfair_matrix(key):
    key = "".join([c.upper() for c in key if c.isalpha()]).replace("J", "I")
    matrix = []
    used = set()
    for char in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in used and char != "J":
            matrix.append(char)
            used.add(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def playfair_cipher(text, key, mode='encrypt'):
    matrix = generate_playfair_matrix(key)
    pos = {matrix[r][c]: (r, c) for r in range(5) for c in range(5)}
    text = "".join([c.upper() for c in text if c.isalpha()]).replace("J", "I")
    
    digrams = []
    i = 0
    while i < len(text):
        char1 = text[i]
        if i + 1 < len(text):
            char2 = text[i+1]
            if char1 == char2:
                digrams.append(char1 + 'X')
                i += 1
            else:
                digrams.append(char1 + char2)
                i += 2
        else:
            digrams.append(char1 + 'X')
            i += 1
            
    result = ""
    for d in digrams:
        r1, c1 = pos[d[0]]
        r2, c2 = pos[d[1]]
        
        if r1 == r2:
            shift = 1 if mode == 'encrypt' else -1
            result += matrix[r1][(c1+shift)%5] + matrix[r2][(c2+shift)%5]
        elif c1 == c2:
            shift = 1 if mode == 'encrypt' else -1
            result += matrix[(r1+shift)%5][c1] + matrix[(r2+shift)%5][c2]
        else:
            result += matrix[r1][c2] + matrix[r2][c1]
            
    return result

# d) Hill Cipher (Matriks 2x2)
def hill_cipher(text, matrix_str, mode='encrypt'):
    try:
        matrix_vals = list(map(int, matrix_str.split(',')))
        if len(matrix_vals) != 4: return "Error: Masukkan tepat 4 angka."
        key_matrix = np.array(matrix_vals).reshape(2, 2)
        
        text = "".join([c.upper() for c in text if c.isalpha()])
        if len(text) % 2 != 0: text += 'X'
        
        result = ""
        for i in range(0, len(text), 2):
            vector = np.array([[ord(text[i]) - 65], [ord(text[i+1]) - 65]])
            if mode == 'encrypt':
                calc = np.dot(key_matrix, vector) % 26
            else:
                det = int(np.round(np.linalg.det(key_matrix)))
                det_inv = mod_inverse(det % 26, 26)
                if det_inv == -1: return "Error: Matriks kunci ini tidak bisa didekripsi (Determinan tidak memiliki invers)."
                adj = np.array([[key_matrix[1][1], -key_matrix[0][1]], [-key_matrix[1][0], key_matrix[0][0]]])
                inv_matrix = (det_inv * adj) % 26
                calc = np.dot(inv_matrix, vector) % 26
            
            result += chr(int(calc[0][0]) + 65) + chr(int(calc[1][0]) + 65)
        return result
    except Exception as e:
        return "Error: Format matriks salah. Gunakan 4 angka dipisah koma (contoh: 3,3,2,5)"

# e) Enigma Cipher (Simulasi 1 Rotor Berputar)
def enigma_cipher(text, start_pos, mode='encrypt'):
    result = []
    text = text.upper()
    current_shift = start_pos
    
    for char in text:
        if char.isalpha():
            x = ord(char) - 65
            if mode == 'encrypt':
                new_char = chr(((x + current_shift) % 26) + 65)
            else:
                new_char = chr(((x - current_shift) % 26) + 65)
            result.append(new_char)
            # Rotor berputar 1 step setiap kali huruf diproses
            current_shift = (current_shift + 1) % 26
        else:
            result.append(char)
    return "".join(result)