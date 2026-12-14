from pydantic import BaseModel, ValidationError
from typing import Optional
from datetime import datetime


class Reservation(BaseModel):
    customer_name: str
    reservation_date: datetime
    no_of_guest: int
    optional_special_request: Optional[str] = None


def create_reservation(dict):
    try:
        reservation = Reservation(**dict)
        print(f"the number of guest available for {reservation.customer_name} at the specified date of {reservation.reservation_date} is only {reservation.no_of_guest} guest")
    except ValidationError as e:
        print(f"the {e} is the issue")


dict1 = {
    "customer_name": "malik",
    "reservation_date": datetime(2024, 10, 3, 19, 0),
    "no_of_guest": 10,
    "optional_special_request": "strictly by registration"
}

create_reservation(dict1)
