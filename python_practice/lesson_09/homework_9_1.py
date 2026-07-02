class Rhombus:

    def __init__(self, side_a, angle_a):
        self.side_a = side_a
        self.angle_a = angle_a

    def __setattr__(self, name, value):
        if name == "side_a":
            if value <= 0:
                raise ValueError("Довжина сторони повинна бути більшою за 0")

        if name == "angle_a":
            if value <= 0 or value >= 180:
                raise ValueError("Кут повинен бути в межах від 0 до 180")

            super().__setattr__("angle_b", 180 - value)

        super().__setattr__(name, value)


rhombus = Rhombus(10, 60)

print(f"Сторона: {rhombus.side_a}")
print(f"Кут A: {rhombus.angle_a}")
print(f"Кут B: {rhombus.angle_b}")

print()

rhombus.angle_a = 100

print("Після зміни кута:")
print(f"Кут A: {rhombus.angle_a}")
print(f"Кут B: {rhombus.angle_b}")