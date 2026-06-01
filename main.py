#15-masala
class Hospital:
    def __init__(self, name, patients):
        self.name = name
        self.__patients = patients

    @property
    def patients(self):
        return self.__patients

    @patients.setter
    def patients(self, count):
        self.__patients = count

h1 = Hospital("Shifo", 50)

print(h1.patients)

h1.patients = 70
print(h1.patients)
