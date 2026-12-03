from enum import Enum


class Status(Enum):

    RENTED = "rented"
    AVAILABLE = "available"


class Vehicle_type(Enum):

    SEDAN = "sedan"
    SUV = "suv"


class Client():

    def __init__(self, client_name: str, client_id: int):
        self.client_id = client_id
        self.client_name = client_name


class Vehicle():

    def __init__(self, vehicle_id, vehicle_name:str, model:int, status: Status, vehicle_type: Vehicle_type):
        self.vehicle_id = vehicle_id
        self.vehicle_name = vehicle_name
        self.model = model
        self.status: Status = status
        self.vehicle_type: Vehicle_type = vehicle_type

    def __repr__(self):
        return f"{self.vehicle_id}, {self.vehicle_name},{self.model},{self.status.value},{self.vehicle_type.value}"


class Dealer():

    def __init__(self, dealer_id:int, dealer_name: str, inventory: dict[str:list[Vehicle]] | None = None):
        self.dealer_id = dealer_id
        self.dealer_name = dealer_name
        self.inventory: dict[str, list[Vehicle]] = dict(inventory) if inventory is not None else {}


    def add_vehicle(self, vehicle: Vehicle):
        self.inventory.setdefault(self.dealer_name, []).append(vehicle)

        


class Rental_app():

    def __init__(self, dealer: list[Dealer], vehicle: list[Vehicle], client: list[Client]):
        self.dealer: list = dealer
        self.client: list = client
        self.vehicle: list = vehicle




if __name__ == "__main__":

    honda = Vehicle(1, "civic", 2026, Status.AVAILABLE, Vehicle_type.SEDAN)
    max_dealer = Dealer(22, 'max') 

    max_dealer.add_vehicle(honda)
    print (max_dealer.inventory)

