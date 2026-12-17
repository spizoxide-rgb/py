class Employee:
    def show(self):
        print("This is Employee")


class Clerk(Employee):
    pass


class SoftwareEngineer(Employee):
    pass


class TeamLeader(SoftwareEngineer):
    pass


a = Clerk()
b = SoftwareEngineer()
c = TeamLeader()

a.show()
b.show()
c.show()
