class OrderProcessor:
    def __init__(self, order_data, notifier):
        """
        order_data: dict with keys: unit_price, quantity, customer_email, customer_phone
        notifier: a string representing the notification method ("email" or "sms")
        """
        self.order_data = order_data
        self.notifier = notifier

    def process_order(self):
        # Validation
        if self.order_data['quantity'] <= 0:
            raise ValueError("Quantity must be positive")

        # Calculation
        total = self.order_data['unit_price'] * self.order_data['quantity']

        # Save (directly to file)
        with open("orders.txt", "a") as f:
            f.write(str(self.order_data) + "\n")

        # Notification (hard-coded branching)
        if self.notifier == "email":
            self._send_email(total)
        elif self.notifier == "sms":
            self._send_sms(total)
        else:
            raise ValueError("Unsupported notifier type")

    def _send_email(self, total):
        print(f"Email to {self.order_data['customer_email']}: Your order total is {total}")

    def _send_sms(self, total):
        print(f"SMS to {self.order_data['customer_phone']}: Your order total is {total}")


def main():
    order = {
        'unit_price': 10.0,
        'quantity': 3,
        'customer_email': "customer@example.com",
        'customer_phone': "+1234567890"
    }
    processor = OrderProcessor(order, "email")
    processor.process_order()


if __name__ == "__main__":
    main()