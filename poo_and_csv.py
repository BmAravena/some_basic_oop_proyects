import pandas as pd

############### Archives ################
df = pd.read_csv(r'data/developers.csv')

############### Classes ################
class Human():
    def __init__(self, full_name: str, age: int, nacionality: str):
        self.full_name = full_name
        self.age = age
        self.nacionality = nacionality

class Developer(Human):
    def __init__(self, full_name: str, age: int, nacionality: str, 
                 programming_language: str, location: str, salary: float):
        super().__init__(full_name, age, nacionality)

        self.programming_language = programming_language
        self.location = location
        self.salary = salary
    
    def my_information(self):
        print(f"Full name: {self.full_name}")
        print(f"Age: {self.age}")
        print(f"Nacionality: {self.nacionality}")
        print(f"Programming language: {self.programming_language}")
        print(f"Location: {self.location}")
        print(f"Salary: {self.salary}\n")


class Company():
    def __init__(self, company_name, year_fundation):
        self.company_name = company_name
        self.year_fundation = year_fundation
        self.developers_list = []

    def average_salary(self):
        return df["salary"].mean()

        
    def get_developers(self):
        for dev in self.developers_list:
            dev.my_information()

    def create_developers(self):
        for row in df.itertuples(index=False):
            self.developers_list.append(
                Developer(full_name=row.full_name,
                          age=row.age,
                          nacionality=row.nacionality,
                          programming_language=row.programming_language,
                          location=row.location,
                          salary=row.salary))

    def get_senior_developers(self):
        senior = df[df["salary"] > 2000000]
        return senior
    

############### Main ################
#developer_1 = Developer("Benjamín Aravena", 23, "Chilean", "Python-Java", 
                     #   "Brisbane", 1459000.0)


company_1 = Company("WLRD", "1998")
company_1.create_developers()
company_1.get_developers()
print(company_1.average_salary())
print(company_1.get_senior_developers())







