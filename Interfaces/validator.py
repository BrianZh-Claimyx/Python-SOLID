from abc import ABC, abstractmethod

class Validator(ABC):
    @abstractmethod
    def validate(self, order_data):
        pass