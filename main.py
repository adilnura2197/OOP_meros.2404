class Oyin:
    def __init__(self, nomi):
        self.nomi = nomi

    def boshlash(self):
        print("O‘yin boshlandi", end="")

class Shaxmat(Oyin):
    def boshlash(self):
        super().boshlash()
        print(", Shaxmat boshlandi")


o1 = Oyin("O‘yin")
s1 = Shaxmat("Shaxmat")

o1.boshlash()
s1.boshlash()


class Bino:
    def __init__(self, manzil):
        self.manzil = manzil

    def info(self):
        print("Bino mavjud", end="")

class Maktab(Bino):
    def info(self):
        super().info()
        print(", Bu maktab")


b1 = Bino("Toshkent")
m1 = Maktab("Toshkent")

b1.info()
m1.info()


class Qush:
    def __init__(self, nomi):
        self.nomi = nomi

    def uchish(self):
        print("Uchmoqda", end="")

class Kabutar(Qush):
    def uchish(self):
        super().uchish()
        print(", Kabutar uchmoqda")


q1 = Qush("Qush")
k1 = Kabutar("Kabutar")

q1.uchish()
k1.uchish()
