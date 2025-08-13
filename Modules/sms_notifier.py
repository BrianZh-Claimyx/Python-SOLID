from Interfaces.notifier import Notifier

class SmsNotifier(Notifier):
    def notify(self,order_data,message):
        print(f'SMS to {order_data['customer_phone']}:{message}')