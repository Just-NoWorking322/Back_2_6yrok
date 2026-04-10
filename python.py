# class User:
#     def account(self, name):
#         self.name = name 

# class Swiminng:
#     def can(self, swim):
#         self.swim = swim

# class Human(User, Swiminng):
#     pass 


# # MRO - Method Resolution Order = это порядок 
# # в котором ищутся методы слева на право сверху вниз 
# class B:
#     def hello(self):
#         print("B")
# class A:
#     def hello(self):
#         print("A")

# class C(A, B):
#     pass 

# obj = C()
# obj.hello()
# # print(C.hello())

# class B:
#     @classmethod
#     def hello(cls):
#         print(f"Это класс {cls.__name__}, метод из B")

# class A:
#     @classmethod
#     def hello(cls):
#         print(f"Это класс {cls.__name__}, метод из A")

# class C(A, B):
#     pass

# C.hello()


# # Задание
# # Создать класс Archer с методом attack (стреляет из лука).
# # Создать класс Mage с методом attack (колдует).
# # Создать класс MagicArcher, который наследует обоих.

# # Задание: * Поменять порядок наследования и проверить, чем атакует персонаж.
# # Использовать super().attack(), чтобы герой сначала стрелял, а потом колдовал (по цепочке MRO).

# class Archer:
#     def attack(self):
#         print("стреляет из лука")

# class Mage:
#     def attack(self):
#         print("колдует")

# class MagicArcher(Mage, Archer):
#     def attack(self):
#         return super().attack()

    
# print("Герой начинает действие")
# hero = MagicArcher()
# hero.attack()



class Archer:
    def attack(self):
        print("стреляет из лука")
        super().attack()

class Mage:
    def attack(self):
        print("колдует")

class MagicArcher(Mage, Archer):
    def attack(self):
        print("Герой атакует двумя способами")
        super().attack()


hero = MagicArcher()
hero.attack()