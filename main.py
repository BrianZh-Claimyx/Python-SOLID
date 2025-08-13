from Modules.orderprocessor import OrderProcessor
from Modules.orderoperator import OrderOperator
from Modules.datavalidator import DataValidator
from Modules.fileexporter import FileExporter
from Modules.email_notifier import EmailNotifier
from Modules.sms_notifier import SmsNotifier

def main():
    order = {
        'unit_price': 10.0,
        'quantity': 3,
        'customer_email': "customer@example.com",
        'customer_phone': "+1234567890"
    }
    processor = OrderProcessor(order,
                                FileExporter(), EmailNotifier(), 
                                OrderOperator(), DataValidator())
    processor.process_order()
    AttachSmsNotifier(processor)
    processor.process_order()
    # processor = OrderProcessor(order, "email")
    # processor.process_order()

def AttachEmailNotifier(orderProcessor : OrderProcessor):
    orderProcessor.notifier = EmailNotifier()
def AttachSmsNotifier(orderProcessor : OrderProcessor):
    orderProcessor.notifier = SmsNotifier()


if __name__ == "__main__":
    main()