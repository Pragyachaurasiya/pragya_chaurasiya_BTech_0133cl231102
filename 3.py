# ==========================
# Q3 Hybrid Inheritance
# ==========================
# Q3. Create a Hybrid Inheritance program: (3 Marks)
# • Father: property(), business()
# • Son(Father): study()
# • Daughter(Father): dance()
# • GrandChild(Son, Daughter): gaming()
# Create object of GrandChild and call ALL methods.

class Father:
    def property(self):
        print("Father Property")

    def business(self):
        print("Father Business")


class Son(Father):
    def study(self):
        print("Son Studies")


class Daughter(Father):
    def dance(self):
        print("Daughter Dances")


class GrandChild(Son, Daughter):
    def gaming(self):
        print("GrandChild Gaming")


print("\n===== Q3 Hybrid Inheritance =====")
g = GrandChild()

g.property()
g.business()
g.study()
g.dance()
g.gaming()
