"""
5. D - Dependency Inversion Principle (DIP)

The Rule: High-level modules shouldn't depend on low-level modules. Both should depend on abstractions.

Real-World Analogy:
    Your TV remote (high-level) doesn't care which TV brand (low-level) you have.
    It works through a standard interface (infrared signals).
"""

print("5. DEPENDENCY INVERSION PRINCIPLE (DIP)")

# ❌ BAD EXAMPLE - Direct dependency on concrete class

class EmailSender:
    def send(self, message):
        print(f"Sending EMAIL: {message}")

class Notification:
    def __init__(self):
        self.sender = EmailSender()  # LOCKED to email!
    
    def notify(self, message):
        self.sender.send(message)

# Using bad example
notification = Notification()
notification.notify("Your order is ready!")

# "- Notification is LOCKED to EmailSender"
# "- Can't switch to SMS without changing Notification code"
# "- Tightly coupled - hard to test and extend"

# Want SMS? Must create a new class!
class SMSNotification:
    def __init__(self):
        self.sender = self  # Different implementation
    
    def send(self, message):
        print(f"Sending SMS: {message}")
    
    def notify(self, message):
        self.send(message)

sms = SMSNotification()
sms.notify("Your order is ready!")

# ✅ GOOD EXAMPLE - Depend on abstraction

class MessageSender:
    """Abstract interface - defines the contract"""
    def send(self, message):
        pass

class EmailSender(MessageSender):
    def send(self, message):
        print(f"✓ Sending EMAIL: {message}")

class SMSSender(MessageSender):
    def send(self, message):
        print(f"✓ Sending SMS: {message}")

class PushNotificationSender(MessageSender):
    def send(self, message):
        print(f"✓ Sending PUSH notification: {message}")

class Notification:
    def __init__(self, sender: MessageSender):
        self.sender = sender  # Flexible - accepts ANY MessageSender!
    
    def notify(self, message):
        self.sender.send(message)

# Using good example - Easy to switch!
email_notification = Notification(EmailSender())
email_notification.notify("Your order is ready!")

sms_notification = Notification(SMSSender())
sms_notification.notify("Your order is ready!")

push_notification = Notification(PushNotificationSender())
push_notification.notify("Your order is ready!")

print("\n✅ WHY IS THIS GOOD?")
print("- Notification depends on MessageSender (abstraction)")
print("- Easy to switch between Email, SMS, Push, etc.")
print("- Loosely coupled - easy to test and extend")
print("- Can add new senders without changing Notification")
