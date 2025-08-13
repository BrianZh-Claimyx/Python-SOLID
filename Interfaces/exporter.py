from abc import ABC, abstractmethod

class Exporter(ABC):
    @abstractmethod
    def export(self, order_data):
        pass