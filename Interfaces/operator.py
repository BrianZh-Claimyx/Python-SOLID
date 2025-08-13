from abc import ABC, abstractmethod

class Operator(ABC):
    @abstractmethod
    def perform_op(self,order_data):
        pass