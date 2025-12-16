"""
2. O - Open/Closed Principle (OCP)
The Rule: Classes should be Open for extension, but Closed for modification.
Translation: You should be able to add new features without rewriting existing code.
"""

print("2. OPEN/CLOSED PRINCIPLE (OCP)")

# ❌  EXAMPLE - Must modify class to add new features


class PaymentProcessor:
    def process_payment(self, payment_type, amount):
        if payment_type == "credit_card":
            print(f"Processing ${amount} via Credit Card")
        elif payment_type == "paypal":
            print(f"Processing ${amount} via PayPal")
        elif payment_type == "bitcoin":
            print(f"Processing ${amount} via Bitcoin")
        # What if we want to add Apple Pay? Must MODIFY this class!

processor = PaymentProcessor()
processor.process_payment("credit_card", 100)
processor.process_payment("paypal", 200)

# "- To add new payment method, we must MODIFY existing code"
# "- Risk of breaking existing functionality"
# "- Violates 'Closed for modification' principle"

# ✅ GOOD EXAMPLE - Extend by adding new classes

class PaymentMethod:
    """Base class - defines the interface"""
    def process(self, amount):
        pass

class CreditCardPayment(PaymentMethod):
    def process(self, amount):
        print(f"✓ Processing ${amount} via Credit Card")

class PayPalPayment(PaymentMethod):
    def process(self, amount):
        print(f"✓ Processing ${amount} via PayPal")

class BitcoinPayment(PaymentMethod):
    def process(self, amount):
        print(f"✓ Processing ${amount} via Bitcoin")

# Want to add Apple Pay? Just create new class, no modifications!
class ApplePayPayment(PaymentMethod):
    def process(self, amount):
        print(f"✓ Processing ${amount} via Apple Pay")

# Using good example
card_pay =  CreditCardPayment()
paypal_pay = PayPalPayment()
bit_coin_pay =  BitcoinPayment()
apple_pay = ApplePayPayment()

card_pay.process(100)
paypal_pay.process(100)
bit_coin_pay.process(100)
apple_pay.process(100)

print("\n✅ WHY IS THIS GOOD?")
print("- Add new payment methods WITHOUT modifying existing code")
print("- Existing code remains untouched and safe")
print("- Easy to extend functionality")
