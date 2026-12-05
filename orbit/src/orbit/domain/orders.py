from datetime import datetime, timezone
from decimal import Decimal
from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, field_validator


class OrderSide(StrEnum):
    BUY = "buy"
    SELL = "sell"


class OrderType(StrEnum):
    MARKET = "market"
    LIMIT = "limit"


class OrderStatus(StrEnum):
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    FILLED = "filled"


class PaperOrderRequest(BaseModel):
    instrument_id: str = Field(min_length=1, max_length=128)
    side: OrderSide
    order_type: OrderType
    quantity: Decimal = Field(gt=0)
    limit_price: Decimal | None = Field(default=None, gt=0)

    @field_validator("limit_price")
    @classmethod
    def require_limit_price_for_limit_orders(cls, value, info):
        if info.data.get("order_type") == OrderType.LIMIT and value is None:
            raise ValueError("limit_price is required for limit orders")
        return value


class PaperOrder(BaseModel):
    order_id: UUID = Field(default_factory=uuid4)
    request: PaperOrderRequest
    status: OrderStatus
    simulated: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    message: str


def simulate_paper_order(request: PaperOrderRequest) -> PaperOrder:
    """Accept an order into the paper simulator; never sends an external order."""
    return PaperOrder(
        request=request,
        status=OrderStatus.ACCEPTED,
        simulated=True,
        message="Accepted by paper simulator only; no broker order was transmitted.",
    )
