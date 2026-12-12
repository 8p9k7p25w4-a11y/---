class DeliveryAddress:
    def __init__(self, city: str, street: str, building_number: int):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self) -> str:
        return f"Building {self.BuildingNumber}, {self.Street}, {self.City}"


class Shipment:
    def __init__(
        self,
        tracking_code: str,
        description: str,
        weight: float,
        delivery_fee: float,
        destination: DeliveryAddress,
    ):
        self.__TrackingCode = tracking_code
        self.__Description = ""
        self.__Weight = 0.0
        self.__DeliveryFee = 0.0

        self.Description = description
        self.Weight = weight
        self.set_delivery_fee(delivery_fee)
        self.Destination = destination

    @property
    def TrackingCode(self) -> str:
        return self.__TrackingCode

    @property
    def Description(self) -> str:
        return self.__Description

    @Description.setter
    def Description(self, value: str):
        if isinstance(value, str) and value.strip():
            self.__Description = value.strip()
        else:
            self.__Description = "General Shipment"

    @property
    def Weight(self) -> float:
        return self.__Weight

    @Weight.setter
    def Weight(self, value: float):
        if value > 0:
            self.__Weight = float(value)
        else:
            self.__Weight = 1.0

    @property
    def DeliveryFee(self) -> float:
        return self.__DeliveryFee

    def set_delivery_fee(self, fee: float):
        if fee > 0:
            self.__DeliveryFee = float(fee)
        else:
            self.__DeliveryFee = 0.0

    @property
    def EstimatedCost(self) -> float:
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee: float):
        if new_fee > 0:
            self.set_delivery_fee(new_fee)

    def PrintShipment(self):
        print("-" * 40)
        print(f"Tracking Code : {self.TrackingCode}")
        print(f"Description   : {self.Description}")
        print(f"Weight        : {self.Weight} kg")
        print(f"Delivery Fee  : {self.DeliveryFee:.2f}")
        print(f"Estimated Cost: {self.EstimatedCost:.2f}")
        dest_str = self.Destination.GetFullAddress() if self.Destination else "N/A"
        print(f"Destination   : {dest_str}")
        print("-" * 40)


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def indexer(self, index: int, value: Shipment = "GET_MODE"):
        if index < 0 or index >= len(self.__shipments):
            if value == "GET_MODE":
                return None
            return
        if value == "GET_MODE":
            return self.__shipments[index]
        self.__shipments[index] = value

    def AddShipment(self, shipment: Shipment) -> bool:
        if shipment is None:
            return False
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def FindByTrackingCode(self, code: str):
        if not code or not code.strip():
            return None
        target = code.strip().lower()
        for shipment in self.__shipments:
            if shipment is not None and shipment.TrackingCode.strip().lower() == target:
                return shipment
        return None


def read_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Please enter a valid number.")


def read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid integer. Please enter a whole number.")


def main():
    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b & c. Read data for three shipments, create each Shipment, and add to DeliveryCenter
    for i in range(3):
        print(f"\n=== Enter details for Shipment #{i + 1} ===")
        tracking_code = input("Tracking Code: ")
        description = input("Description: ")
        weight = read_float("Weight (kg): ")
        delivery_fee = read_float("Delivery Fee: ")
        city = input("City: ")
        street = input("Street: ")
        building_number = read_int("Building Number: ")

        address = DeliveryAddress(city, street, building_number)
        shipment = Shipment(tracking_code, description, weight, delivery_fee, address)

        added = center.AddShipment(shipment)
        print("Shipment added successfully." if added else "Delivery center is full.")

    # d. Print the three shipments using the method indexer
    print("\n=== All Stored Shipments (Using Indexer) ===")
    for i in range(3):
        current = center.indexer(i)
        if current is not None:
            current.PrintShipment()

    # e & f. Search by tracking code
    search_code = input("\nEnter a tracking code to search: ")
    found = center.FindByTrackingCode(search_code)
    if found is not None:
        print("\nShipment found:")
        found.PrintShipment()
    else:
        print("Shipment not found.")

    # g. Demonstrate the DeliveryAddress class copy behavior
    print("\n=== DeliveryAddress Class Copy Behavior ===")
    original_address = DeliveryAddress("Cairo", "Tahrir Street", 12)
    copied_address = original_address  # Copies reference to the same object

    copied_address.City = "Alexandria"
    copied_address.BuildingNumber = 45

    print("Original Address :", original_address.GetFullAddress())
    print("Copied Address   :", copied_address.GetFullAddress())


if __name__ == "__main__":
    main()
