from temperature import Temperature

class Calorie: 

    def __init__(self, weight, height, age, temperature):
        self.weight = weight
        self.height = height
        self.age = age
        self.temperature = temperature


    def calculate(self):
        result = 10 * self.weight + 6.5 * self.height + 5 - self.temperature * 10
        return result

    def get_kj(self):
        kc = self.calculate()
        return kc * 4.184

    def kj_to_file(self):
        file_path = "calories.txt"
        kj = self.get_kj()
        with open(file_path, 'w') as file: file.write(str(kj))



if __name__ == "__main__":
    temperature = Temperature(country="italy", city="rome").get()
    calorie = Calorie(weight=80, height = 190, age=32, temperature= temperature)
    print(calorie.calculate())