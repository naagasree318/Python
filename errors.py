class CouponError(Exception):
    """Base class for errors raised while checking coupons."""
    pass

class InvalidCouponError(CouponError):
    """Raised when a coupon is invalid."""
    pass

class ExpiredCouponError(CouponError):
    """Raised when a coupon's validity period has expired."""
    pass

class CouponAlreadyUsedError(CouponError):
    """Raised when a coupon has already been redeemed."""
    pass

class CouponFileError(CouponError):
    """Raised when there is an issue with the coupon file like missing or unreadable."""
    pass