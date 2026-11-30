# CS3 Pair Assessment: Fare System
# Authors: (Ramon Ricardo Y. Atensor, Andreas Don T. Morao)
# Section: 9 - Potassium

from abc import ABC, abstractmethod

class Vehicle(ABC):
  """Abstract base class for every public vehicle."""
  def __init__(self, plate_number, capacity):
    self.__plate_number = plate_number
    self.__capacity = capacity
  
  def get_plate_number(self):
    return self.__plate_number

  def set_plate_number(self, plate_number):
    self.__plate_number = plate_number

  def get_capacity(self):
      return self.__capacity

  def set_capacity(self, capacity):
      self.__capacity = capacity

# TODO (Part 2): write get_capacity() and set_capacity(capacity).
# set_capacity only accepts a whole number greater than 0.
# Otherwise, print "Invalid capacity." and keep the old value.

  @abstractmethod
  def compute_fare(self, distance_km):
    pass

  @abstractmethod
  def describe(self):
    pass

# ===== Jeepney class (Developer A) =====
class Jeepney(Vehicle):
  def __init__(self, plate_number, capacity, route):
      super().__init__(plate_number, capacity)
      self.__route = route

  def get_route(self):
      return self.__route

  def set_route(self, route):
      self.__route = route
# Computes for the fare of the ride, with a base fare of 13.00 pesos and an extra 1.80 pesos for every kilometer
  def compute_fare(self, distance_km):
      if distance_km <= 4:
        return 13.00
      elif distance_km > 4:
        return round(13.00 + (distance_km - 4) * 1.80, 2)
      else:
        return "Invalid"
# Displays the info of the jeepney's plate number, route, and capacity
  def describe(self):
      return f"Jeepney: {self.get_plate_number()} | Route: {self.get_route()} | Seats: {self.get_capacity()}."

# ===== Tricycle class (Developer B) =====
class Tricycle(Vehicle):
  def __init__(self,plate_number,capacity,barangay):
    super().__init__(plate_number,capacity)
    self.__barangay=barangay

  def get_barangay(self):
    return self.__barangay

  def set_barangay(self,barangay):
    if barangay!="":
      self.__barangay=brangay
# Computes for the fare of the ride, with a base fare of 20 pesos and an extra 5 pesos for every kilometer
  def compute_fare(self,distance_km):
    if 0<distance_km<=2:
      return 20
    elif distance_km>2:
      return round(20.00 + (distance_km - 2) * 5, 2)
    else:
      return "Invalid"
# Displays the info of the tricycle's plate number, destination, and capacity
  def describe(self):
    return f"Tricycle: {self.get_plate_number()} | Barangay: {self.get_barangay()} | Seats: {self.get_capacity()}."

# ===== Test code (Part 6 only) =====
jeep = Jeepney("NXT 4521", 22, "Cubao - Quiapo")
trike = Tricycle("TRX 108", 3, "San Isidro")
print(jeep.describe())
print(f"Jeepney fare, 3 km: {jeep.compute_fare(3):.2f}")
print(f"Jeepney fare, 10 km: {jeep.compute_fare(10):.2f}")
print(trike.describe())
print(f"Tricycle fare, 2 km: {trike.compute_fare(2):.2f}")
print(f"Tricycle fare, 5 km: {trike.compute_fare(5):.2f}")
