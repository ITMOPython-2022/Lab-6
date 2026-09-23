class Employee:
    def __init__(self, work_hours, hourly_rate, bonus_coefficient):
        self.work_hours = work_hours
        self.hourly_rate = hourly_rate
        self.bonus_coefficient = bonus_coefficient

    def salary(self):
        return self.work_hours * self.hourly_rate

    def bonus(self):
        return self.salary() * self.bonus_coefficient

    def salary_per_hour(self):
        return self.salary() / self.work_hours

    def info(self):
        print(f"Hours: {self.work_hours}")
        print(f"Hourly rate: {self.hourly_rate}")
        print(f"Bonus coefficient: {self.bonus_coefficient}")
        print(f"Salary: {self.salary():.2f}")
        print(f"Bonus: {self.bonus():.2f}")
        print(f"Salary per hour: {self.salary_per_hour():.2f}")

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Only employees of the same class can be added")

        return type(self)(
            self.work_hours + other.work_hours,
            (self.hourly_rate + other.hourly_rate) / 2,
            (self.bonus_coefficient + other.bonus_coefficient) / 2,
        )


class SeniorEmployee(Employee):
    def __init__(self, work_hours, hourly_rate, bonus_coefficient, projects_count):
        super().__init__(work_hours, hourly_rate, bonus_coefficient)
        self.projects_count = projects_count

    def bonus(self):
        return super().bonus() + self.projects_count * 5000

    def salary_per_hour(self):
        return (self.salary() + self.bonus()) / self.work_hours

    def info(self):
        print("Senior employee")
        super().info()
        print(f"Projects count: {self.projects_count}")

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Only employees of the same class can be added")

        return SeniorEmployee(
            self.work_hours + other.work_hours,
            (self.hourly_rate + other.hourly_rate) / 2,
            (self.bonus_coefficient + other.bonus_coefficient) / 2,
            self.projects_count + other.projects_count,
        )


class Director(Employee):
    def __init__(self, work_hours, hourly_rate, bonus_coefficient, departments_count):
        super().__init__(work_hours, hourly_rate, bonus_coefficient)
        self.departments_count = departments_count

    def bonus(self):
        return super().bonus() + self.departments_count * 15000

    def salary_per_hour(self):
        return (self.salary() + self.bonus()) / self.work_hours

    def info(self):
        print("Director")
        super().info()
        print(f"Departments count: {self.departments_count}")

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Only employees of the same class can be added")

        return Director(
            self.work_hours + other.work_hours,
            (self.hourly_rate + other.hourly_rate) / 2,
            (self.bonus_coefficient + other.bonus_coefficient) / 2,
            self.departments_count + other.departments_count,
        )


def main():
    employee = Employee(160, 600, 0.15)
    senior = SeniorEmployee(168, 900, 0.25, 3)
    director = Director(176, 1500, 0.35, 2)
    second_senior = SeniorEmployee(150, 850, 0.2, 2)

    print("Lab 6. Variant 10")
    print("Base employee")
    employee.info()
    print()

    senior.info()
    print()

    director.info()
    print()

    combined_senior = senior + second_senior
    print("Result of SeniorEmployee + SeniorEmployee")
    combined_senior.info()


if __name__ == "__main__":
    main()
