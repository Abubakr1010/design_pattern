from enum import Enum


class Status(Enum):

    RENTED = "rented"
    AVAILABLE = "available"


class Vehicle_type(Enum):

    SEDAN = "sedan"
    SUV = "suv"


class Client():

    def __init__(self, client_name: str, client_id: str):
        self.client_id = client_id
        self.client_name = client_name

    
    def __repr__(self):
        return f"{self.client_name}"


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

    def __init__(self, dealer_id:str, dealer_name: str, inventory: dict[str:list[Vehicle]] | None = None):
        self.dealer_id = dealer_id
        self.dealer_name = dealer_name
        self.inventory: dict[str, list[Vehicle]] = dict(inventory) if inventory is not None else {}


    def add_vehicle(self, vehicle: Vehicle):
        self.inventory.setdefault(self.dealer_name, []).append(vehicle)


    def remove_vehicle(self, vehicle_id: str):
        dealer = self.inventory.get(self.dealer_name)
        if dealer:
            self.inventory[self.dealer_name] = [v for v in dealer if v.vehicle_id != vehicle_id]


    def __repr__(self):
            return f"Dealer(name={self.dealer_name!r})"
      

class Rental_app():

    def __init__(self, dealer: list[Dealer] | Dealer, vehicle: list[Vehicle], client: list[Client], avaiable_inventory: dict[Dealer:list[Vehicle]] | None = None):
        self.dealers: list[Dealer] = [dealer] if isinstance(dealer, Dealer) else list(dealer)
        self.clients: list = client
        self.vehicles: list = vehicle
        self.available_inventory : dict[Dealer, list[Vehicle]] = dict(self.available_inventory) if avaiable_inventory is not None else {}


    def available(self):
        for dealer in self.dealers:
            vehicles = dealer.inventory.get(dealer.dealer_name, [])
            self.available_inventory[dealer] = [v for v in vehicles if vehicle.status == 'available']




if __name__ == "__main__":

    vehicle = Vehicle('v-1', "civic", 2026, Status.AVAILABLE, Vehicle_type.SEDAN)
    dealer = Dealer('d-22', 'max') 
    dealer.add_vehicle(vehicle)
    print (dealer)

    client = Client('c-2', 'tim')


    app = Rental_app(dealer, client, vehicle)

    app.available()
    print(app.available_inventory)
