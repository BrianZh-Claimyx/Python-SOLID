from Modules.orderprocessor import OrderProcessor 

def main():
    order = {
        'unit_price': 10.0,
        'quantity': 3,
        'customer_email': "customer@example.com",
        'customer_phone': "+1234567890"
    }
    # processor = OrderProcessor(order, "email")
    # processor.process_order()


if __name__ == "__main__":
    main()