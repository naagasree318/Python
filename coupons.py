from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from errors import (
    CouponAlreadyUsedError,
    ExpiredCouponError,
    InvalidCouponError,
)


@dataclass
class Coupon:
    code: str
    expiry: date
    discount: str
    status: str = "available"


class CouponBook:
    """Keeps coupon details in memory while the program is running."""

    def __init__(self) -> None:
        self.coupons: dict[str, Coupon] = {}

    def add_coupon(self, code: str, expiry_text: str, discount: str) -> Coupon:
        code = code.strip().upper()
        discount = discount.strip()
        if not code:
            raise ValueError("The code cannot be empty.")
        if code in self.coupons:
            raise ValueError("That code has already been added this session.")

        try:
            expiry = date.fromisoformat(expiry_text.strip())
        except ValueError as exc:
            raise ValueError("Wrong date format.Enter the expiry date in YYYY-MM-DD format.") from exc

        coupon = Coupon(code, expiry, discount.strip())
        self.coupons[code] = coupon
        return coupon
    
    def get_status(self, code: str) -> str:
        code = code.strip().upper()
        coupon = self.coupons.get(code)
        if coupon is None:
            raise InvalidCouponError("That discount code is not recognized.")
        return coupon.status

    def get_coupon(self, code: str) -> Coupon:
        """Find a coupon without changing its status."""
        code = code.strip().upper()
        coupon = self.coupons.get(code)

        if coupon is None:
            raise InvalidCouponError(
                "That discount code is not recognized."         
    
            )

        return coupon
    
    def redeem(self, code: str, today: date | None = None) -> Coupon:
        code = code.strip().upper()
        
        coupon = self.get_coupon(code)

        if coupon.status == "used":
            raise CouponAlreadyUsedError(
                "That discount code has already been used."
            )

        if (today or date.today()) > coupon.expiry:
            raise ExpiredCouponError(
                f"That discount code expired on "
                f"{coupon.expiry.isoformat()}."
            )
        
       

        coupon.status = "used"
        return coupon
