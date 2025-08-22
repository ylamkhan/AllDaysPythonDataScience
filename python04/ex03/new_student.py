import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """
    Generates a random 15-character lowercase string to serve as a unique ID.
    Returns:
        str: A randomly generated ID consisting of lowercase letters.
    """
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """
    Represents a student with a name, surname, status, login, and unique ID.

    Attributes:
        name (str): The student's first name.
        surname (str): The student's last name.
        active (bool): Whether the student is currently
        active (default is True).
        login (str): A generated login name, automatically
        set after initialization.
        id (str): A randomly generated unique student ID, automatically set.
    """
    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False)

    def __post_init__(self):
        """
        Called automatically after the dataclass __init__.
        Sets the `login` and `id` fields using the first
        letter of the name and the full surname,
        and a randomly generated ID respectively.
        """
        self.login = f"{self.name[0]}{self.surname}".capitalize()
        self.id = generate_id()
