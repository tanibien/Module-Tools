from dataclasses import dataclass
from enum import Enum
from typing import Tuple, Dict

class OperatingSystem(Enum):
    MACOS = "macOS"
    ARCH = "Arch Linux"
    UBUNTU = "Ubuntu"

@dataclass(frozen=True)
class Person:
    name: str
    age: int
    # Change List to Tuple to make the class hashable
    preferred_operating_system: Tuple[OperatingSystem, ...]

@dataclass(frozen=True)
class Laptop:
    id: int
    manufacturer: str
    model: str
    screen_size_in_inches: float
    operating_system: OperatingSystem

def calculate_sadness(person: Person, laptop: Laptop) -> int:
    os = laptop.operating_system
    if os in person.preferred_operating_system:
        return person.preferred_operating_system.index(os)
    return 100

def allocate_laptops(people: Tuple[Person, ...], laptops: Tuple[Laptop, ...]) -> Dict[Person, Laptop]:
    remaining_laptops = list(laptops)
    allocation = {}
    
    # Sort people to handle those with specific preferences first (optional but better)
    for person in people:
        best_laptop = None
        min_sadness = 101
        
        for laptop in remaining_laptops:
            sadness = calculate_sadness(person, laptop)
            if sadness < min_sadness:
                min_sadness = sadness
                best_laptop = laptop
        
        if best_laptop:
            allocation[person] = best_laptop
            remaining_laptops.remove(best_laptop)
            
    return allocation

# --- Testing the logic ---
if __name__ == "__main__":
    # Use parentheses () instead of brackets [] to create Tuples
    p1 = Person("Alice", 25, (OperatingSystem.MACOS, OperatingSystem.UBUNTU))
    p2 = Person("Bob", 30, (OperatingSystem.UBUNTU,))
    
    l1 = Laptop(1, "Apple", "MacBook", 13.3, OperatingSystem.MACOS)
    l2 = Laptop(2, "Dell", "XPS", 15.0, OperatingSystem.UBUNTU)
    
    result = allocate_laptops((p1, p2), (l1, l2))
    
    for person, laptop in result.items():
        print(f"{person.name} got {laptop.operating_system.value} (Sadness: {calculate_sadness(person, laptop)})")