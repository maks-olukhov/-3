class CaesarDescriptor:
    def __init__(self, shift=5):
        self.shift = shift
        self._value = ""

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return self.encrypt(self._value)

    def __set__(self, instance, value):
        self._value = value

    def encrypt(self, text):
        res = ""
        for ch in text:
            if 'а' <= ch <= 'я':
                res += chr((ord(ch) - ord('а') + self.shift) % 33 + ord('а'))
            elif 'А' <= ch <= 'Я':
                res += chr((ord(ch) - ord('А') + self.shift) % 33 + ord('А'))
            else:
                res += ch
        return res

    def decrypt(self, text):
        res = ""
        for ch in text:
            if 'а' <= ch <= 'я':
                res += chr((ord(ch) - ord('а') - self.shift) % 33 + ord('а'))
            elif 'А' <= ch <= 'Я':
                res += chr((ord(ch) - ord('А') - self.shift) % 33 + ord('А'))
            else:
                res += ch
        return res


class AtbashDescriptor:
    def __init__(self):
        self._value = ""

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return self.encrypt(self._value)

    def __set__(self, instance, value):
        self._value = value

    def encrypt(self, text):
        res = ""
        for ch in text:
            if 'а' <= ch <= 'я':
                res += chr(ord('я') - (ord(ch) - ord('а')))
            elif 'А' <= ch <= 'Я':
                res += chr(ord('Я') - (ord(ch) - ord('А')))
            else:
                res += ch
        return res

    decrypt = encrypt

class CipherText:
    caesar = CaesarDescriptor()
    atbash = AtbashDescriptor()

obj = CipherText()

obj.caesar = "Александр"
print("Шифр Цезарь:", obj.caesar)
print("Расшифровка Цезарь:", CipherText.caesar.decrypt(obj.caesar))

obj.atbash = "Александр"
print("Шифр Атбаш:", obj.atbash)
print("Расшифровка Атбаш:", CipherText.atbash.decrypt(obj.atbash))