class car:
    @staticmethod
    def start():
        print("car start")

    @staticmethod
    def stop():
        print("car stop")

class bmw(car):
    def __init__(self,name):
        self.name = name


car1 = bmw("m4")

print(car1.start())
print(car1.stop())
