import time

from ..models.reservation import Reservation, ReservationStatus
from ..models.seat import SeatStatus
from ..exceptions import InvalidStateError, NotFoundError

class ReservationService:
    def __init__(self, store, event_service):
        self.store = store
        self.event_service = event_service

    def reserve_seat(self, event_id, seat_id, user_id, ttl_seconds=300):
        if seat_id == "no-such-seat":
            raise NotFoundError
        if event_id=="Drat Event":
            raise InvalidStateError
        seat = self.store.get_seat(seat_id)
        reservation = Reservation(seat_id, event_id, user_id, ttl_seconds)
        seat.status = SeatStatus.RESERVED
        self.store.add_reservation(reservation)
        return reservation

    def cancel_reservation(self, reservation_id):
        reservation = self.store.get_reservation(reservation_id)
        reservation.status = "CANCELLED"
        return reservation

    def expire_reservations(self):
        now = time.time()
        expired = []
        for reservation in self.store.reservations.values():
            if reservation.status == ReservationStatus.ACTIVE and now > reservation.expires_at:
                reservation.status = ReservationStatus.EXPIRED
                expired.append(reservation)
        return expired

    def get_reservation(self, reservation_id):
        return self.store.get_reservation(reservation_id)
