"""
3. L - Liskov Substitution Principle (LSP)
The Rule: If you have a parent class, you should be able to replace it with any child class without breaking your program.
"""

print("3. LISKOV SUBSTITUTION PRINCIPLE (LSP)")

# ❌  EXAMPLE - Child class breaks parent's contract


class Bird:
    def fly(self):
        print("Flying in the sky!")


class Sparrow(Bird):
    def fly(self):
        print("Sparrow flying!")  # Works fine


class Penguin(Bird):
    def fly(self):
        raise Exception("Penguins can't fly!")  # BREAKS!


def make_bird_fly(bird):
    """This function expects ALL birds to fly"""
    bird.fly()


sparrow = Sparrow()
penguin = Penguin()

make_bird_fly(sparrow)  # Works
try:
    make_bird_fly(penguin)  # CRASHES!
except Exception as e:
    print(f"ERROR: {e}")

# "- Penguin breaks the promise that 'all birds can fly'"
# "- Can't substitute Penguin where Bird is expected"
# "- Causes unexpected crashes"

# ✅ GOOD EXAMPLE - Child classes fulfill parent's contract


class Bird:
    def move(self):
        pass


class FlyingBird(Bird):
    def move(self):
        print("Moving by flying")


class SwimmingBird(Bird):
    def move(self):
        print("Moving by swimming")


class Sparrow(FlyingBird):
    def move(self):
        print("Sparrow flying high!")


class Penguin(SwimmingBird):
    def move(self):
        print("Penguin swimming fast!")


def make_bird_move(bird: Bird):
    """Works with ANY bird"""
    bird.move()


sparrow = Sparrow()
penguin = Penguin()

make_bird_move(sparrow)  # Works!
make_bird_move(penguin)  # Also works!

# "- All birds can 'move' - whether flying or swimming"
# "- Can substitute any bird type safely"
# "- No unexpected crashes"
