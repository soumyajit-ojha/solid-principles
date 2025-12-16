class Invoice:
    def __init__(self, items: list):
        self.items = items  # list of prices

    def calculate_total(self):
        return sum(self.items)

    def print_invoice(self):
        print(f"Total Invoice: ${self.calculate_total()}")


# 01. SRP SOLUTION
class Invoice:
    def __init__(self, items):
        self.items = items

    def calculate_total(self):
        print(sum(self.items))


class InvoicePrinter:
    def print_invoice(self, invoice: Invoice):
        print(f"Total price: Rs. {invoice.calculate_total()}")


# 02. OPEN-CLOSE
# You have a Logger class. currently, it logs to the Console.
# Create a system where I can easily add a FileLogger (save to file) without changing the main logging logic.


# class Logger:
#     def log(self, message):
#         print(f"Log to console: {message}")


class Logger:
    def log(self, message: str):
        pass


class ConsoleLogger(Logger):
    def log(self, message: str):
        print(f"consol log : {message}")


class FileLogger(Logger):
    def log(self, message: str):
        print(f"file log: {message}")

msg = "20 send to Paytm"

console = ConsoleLogger()
file = FileLogger()

console.log(message=msg)
file.log(message=msg)

# 03. LSP
# You have a Rectangle class with set_width and set_height. A Square inherits from it.
# In math, a Square is a Rectangle.
# In programming, it's tricky because changing the width of a square must change its height automatically.

# Task: Write code where Square and Rectangle are separate but share a common shape interface (like get_area),
# so we don't force a Square to behave like a mutable Rectangle.
from abc import ABC, abstractmethod


# here we cannot extend its feature for more types of geometry figure
class Rectangle:
    width = 0
    height = 0

    def set_height(self, height):
        self.height = height

    def set_width(self, width):
        self.width = width


# Here we can extend as possible
class Shape(ABC):
    @abstractmethod
    def get_area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, width):
        self.width = width
        self.length = length

    def get_area(self):
        return self.width * self.length


class Squire(Shape):
    def __init__(self, side):
        self.side = side

    def get_area(self):
        return self.side * 2

def area(shape: Shape):
    print(f"Area: {shape.get_area()}")

rect = Rectangle(4, 5)
sq = Squire(4)

# area(rect)  
# area(sq)    


# 04. ISP
# You are building a Smart Home system.
# You have an interface SmartDevice with methods: turn_on(), set_temperature(), play_music().
# A LightBulb needs turn_on but not the others.
# Task: Refactor the interface so LightBulb only implements what it needs,
# while a SmartSpeaker might implement turn_on and play_music


class SmartDevice(ABC):
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def set_temperature(self):
        pass

    @abstractmethod
    def play_music(self):
        pass


class LightBulb(SmartDevice):
    def turn_on(self):
        print("Light turn on")

    def set_temperature(self):
        print("No required")

    def play_music(self):
        print("No required")


# Solution
# 3 different class for 3 actions, these are will use when their term comes.


class ElectricControl(ABC):
    @abstractmethod
    def turn_on(self):
        pass


class TemperatureControl(ABC):
    @abstractmethod
    def set_temperature(self):
        pass


class AudioControl(ABC):
    @abstractmethod
    def play_music(self):
        pass


# turn on bullb
class LightBulb(ElectricControl):
    def turn_on(self):
        print("Bulb Turn on")


# speaker played
class SmartSpeaker(AudioControl, ElectricControl):
    def turn_on(self):
        print("Speaker TUrned on")

    def play_music(self):
        print("Music playing")


def electric_device(device: ElectricControl):
    device.turn_on()


def play_audio(device: AudioControl):
    device.play_music()


bulb = LightBulb()
speaker = SmartSpeaker()

# electric_device(bulb)
# electric_device(speaker)
# play_audio(speaker)

# DIP
# You have a Switch class that turns on a LightBulb.
# Currently, the Switch hard-codes self.bulb = LightBulb().

# Task: Make Switch depend on a Switchable interface,
# so the Switch can turn on a Fan or TV without changing the Switch's code.


# this switch can only able to turn on Light bulb not fan or tv


class LightBulb:
    def turn_on(self):
        print("LightBulb turned on")


class Switch:
    def __init__(self):
        self.bulb = LightBulb()

    def turn_on(self):
        self.bulb.turn_on()


# Solution
# here Switch class not directly look to Switchable, it look for Switchable's child class.


class Switchable(ABC):
    @abstractmethod
    def turn_on(self):
        pass


class Fan(Switchable):
    def turn_on(self):
        print("Fan is on")


class Tv(Switchable):
    def turn_on(self):
        print("T.v. is on")


class LightBulb(Switchable):
    def turn_on(self):
        print("Light bulb is on.")


# client
class Switch:
    def __init__(self, item: Switchable):
        self.item = item

    def on(self):
        self.item.turn_on()


light_switch = Switch(LightBulb())
fan_switch = Switch(Fan())
tv_switch = Switch(Tv())

# light_switch.on()
# fan_switch.on()
# tv_switch.on()
