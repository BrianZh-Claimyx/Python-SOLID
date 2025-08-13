from Interfaces.notifier import Notifier

class EmailNotifier(Notifier):
    def notify(self,order_data,message):
        print(f'Email to {order_data['customer_email']}:{message}')