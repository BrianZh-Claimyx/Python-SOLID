from Interfaces.validator import Validator

class DataValidator(Validator):
    def validate(self, order_data):
        self.is_data_dict(order_data)
        self.validate_dict_keys(order_data)
        self.validate_dict_value_types(order_data)
        self.validate_dict_values(order_data)

    @staticmethod
    def is_data_dict(data):
        if isinstance(data, dict) == False:
            raise TypeError("Data must be dict or inherit from dict class")
    @staticmethod
    def validate_dict_keys(data):
        dict_keys = ["unit_price", "quantity", 
                     "customer_email", "customer_phone"]
        for key in dict_keys:
            if key not in data:
                raise ValueError(f'Order data missing {key} key')
    @staticmethod
    def validate_dict_value_types(data):
        if isinstance(data['unit_price'], (float,int)) == False:
            raise ValueError(f'Value of unit_price is not of float or int type')
        if isinstance(data['quantity'], int) == False:
            raise ValueError(f'Value of quantity is not of int type')
        if isinstance(data['customer_email'], str) == False:
            raise ValueError(f'Value of customer_email is not of str type')
        if isinstance(data['customer_phone'], str) == False:
            raise ValueError(f'Value of customer_phone is not of str type')
    @staticmethod
    def validate_dict_values(data):
        if data['unit_price'] < 0:
            raise ValueError(f'unit_price cannot be negative')
        if data['quantity'] < 0:
            raise ValueError(f'quantity cannot be negative')