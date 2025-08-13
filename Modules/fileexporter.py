from Interfaces.exporter import Exporter

class FileExporter(Exporter):
    def export(self, order_data):
        with open("orders.txt", "a") as f:
            f.write(f'{str(order_data)}\n')