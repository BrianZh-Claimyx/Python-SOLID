from Interfaces.operator import Operator

class OrderOperator(Operator):
    def perform_op(self, order_data):
        total = order_data['unit_price'] * order_data['quantity']
        return total