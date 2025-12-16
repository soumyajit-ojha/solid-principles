"""
4. I - Interface Segregation Principle (ISP)
The Rule: Don't force classes to implement methods they don't need.

Real-World Analogy:
    Imagine a gym membership form that forces everyone to choose basketball shoe size,
    swimming cap size, and yoga mat preference—even if you only want to lift weights!
"""

print("4. INTERFACE SEGREGATION PRINCIPLE (ISP)")

# ❌  EXAMPLE - Fat interface forces unnecessary methods


class Worker:
    """Fat interface - everyone must implement everything"""

    def work(self):
        pass

    def eat(self):
        pass

    def sleep(self):
        pass


class Human(Worker):
    def work(self):
        print("Human working...")

    def eat(self):
        print("Human eating...")

    def sleep(self):
        print("Human sleeping...")


class Robot(Worker):
    def work(self):
        print("Robot working...")

    def eat(self):
        print("ERROR: Robot doesn't eat!")  # Forced to implement!

    def sleep(self):
        print("ERROR: Robot doesn't sleep!")  # Forced to implement!


human = Human()
robot = Robot()

human.work()
human.eat()

robot.work()
robot.eat()  # This makes no sense!

# "- Robot forced to implement eat() and sleep()"
# "- Unnecessary methods clutter the code"
# "- Confusing and error-prone"

# ✅ GOOD EXAMPLE - Small, focused interfaces


class Workable:
    """Small interface - only work"""

    def work(self):
        pass


class Eatable:
    """Small interface - only eat"""

    def eat(self):
        pass


class Sleepable:
    """Small interface - only sleep"""

    def sleep(self):
        pass


class Human(Workable, Eatable, Sleepable):
    """Human implements all three"""

    def work(self):
        print("✓ Human working...")

    def eat(self):
        print("✓ Human eating...")

    def sleep(self):
        print("✓ Human sleeping...")


class Robot(Workable):
    """Robot only implements what it needs"""

    def work(self):
        print("✓ Robot working 24/7...")


human = Human()
robot = Robot()

human.work()
human.eat()
human.sleep()

robot.work()  # Robot only does what it can!

# "- Each class implements only what it needs"
# "- No unnecessary methods"
# "- Clean, focused interfaces"
