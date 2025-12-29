class TextDescriptor:
    """Дескриптор для текста"""
    def __set_name__(self, owner, name):
        self.name = f"_{name}"
    
    def __get__(self, obj, objtype=None):
        return getattr(obj, self.name, "")
    
    def __set__(self, obj, value):
        if not isinstance(value, str):
            raise TypeError("Текст должен быть строкой")
        setattr(obj, self.name, value)


class CaesarCipher:
    """Шифр Цезаря"""
    def __init__(self, shift=3):
        self.shift = shift % 26
        self.alphabet_en = 'abcdefghijklmnopqrstuvwxyz'
        self.alphabet_ru = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
    
    def _process(self, text, shift):
        result = []
        for char in text:
            lower_char = char.lower()
            if lower_char in self.alphabet_en:
                alphabet = self.alphabet_en
                is_upper = char.isupper()
            elif lower_char in self.alphabet_ru:
                alphabet = self.alphabet_ru
                is_upper = char != lower_char
            else:
                result.append(char)
                continue
            
            idx = (alphabet.index(lower_char) + shift) % len(alphabet)
            new_char = alphabet[idx].upper() if is_upper else alphabet[idx]
            result.append(new_char)
        
        return ''.join(result)
    
    def encrypt(self, text):
        return self._process(text, self.shift)
    
    def decrypt(self, text):
        return self._process(text, -self.shift)


class AtbashCipher:
    """Шифр Атбаш"""
    def __init__(self):
        self.alphabet_en = 'abcdefghijklmnopqrstuvwxyz'
        self.alphabet_ru = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
    
    def _process(self, text):
        result = []
        for char in text:
            lower_char = char.lower()
            if lower_char in self.alphabet_en:
                alphabet = self.alphabet_en
                is_upper = char.isupper()
            elif lower_char in self.alphabet_ru:
                alphabet = self.alphabet_ru
                is_upper = char != lower_char
            else:
                result.append(char)
                continue
            
            idx = len(alphabet) - 1 - alphabet.index(lower_char)
            new_char = alphabet[idx].upper() if is_upper else alphabet[idx]
            result.append(new_char)
        
        return ''.join(result)
    
    def encrypt(self, text):
        return self._process(text)
    
    def decrypt(self, text):
        return self._process(text)


class CipherProcessor:
    """Обработчик шифров с дескрипторами"""
    text = TextDescriptor()
    
    def __init__(self, text="", cipher_type="caesar", **kwargs):
        self.text = text
        self.cipher = self._create_cipher(cipher_type, **kwargs)
    
    def _create_cipher(self, cipher_type, **kwargs):
        if cipher_type == "caesar":
            return CaesarCipher(kwargs.get('shift', 3))
        elif cipher_type == "atbash":
            return AtbashCipher()
        else:
            raise ValueError("Неизвестный шифр")
    
    def encrypt(self):
        return self.cipher.encrypt(self.text)
    
    def decrypt(self):
        return self.cipher.decrypt(self.text)


# Использование
if __name__ == "__main__":
    # Шифр Цезаря
    caesar = CipherProcessor("Hello Мир!", cipher_type="caesar", shift=3)
    print(f"Цезарь: {caesar.encrypt()} -> {caesar.decrypt()}")
    
    # Шифр Атбаш
    atbash = CipherProcessor("ABCD XYZ", cipher_type="atbash")
    print(f"Атбаш: {atbash.encrypt()} -> {atbash.decrypt()}")