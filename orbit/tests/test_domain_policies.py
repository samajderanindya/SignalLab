import pytest

from orbit.domain.data_rights import (
    DataRightsError,
    DataUseClass,
    assert_customer_display_allowed,
    assert_redistribution_allowed,
)
from orbit.domain.orders import (
    OrderSide,
    OrderStatus,
    OrderType,
    PaperOrderRequest,
    simulate_paper_order,
)


@pytest.mark.parametrize(
    "use_class",
    [DataUseClass.INTERNAL_RESEARCH, DataUseClass.UNKNOWN, DataUseClass.BLOCKED],
)
def test_customer_display_fails_closed(use_class):
    with pytest.raises(DataRightsError):
        assert_customer_display_allowed(use_class)


def test_commercial_display_is_allowed_when_explicitly_licensed():
    assert_customer_display_allowed(DataUseClass.COMMERCIAL_DISPLAY)


def test_redistribution_requires_explicit_permission():
    with pytest.raises(DataRightsError):
        assert_redistribution_allowed(DataUseClass.COMMERCIAL_DISPLAY)
    assert_redistribution_allowed(DataUseClass.REDISTRIBUTION)


def test_paper_order_never_claims_live_execution():
    request = PaperOrderRequest(
        instrument_id="DEMO-ABC",
        side=OrderSide.BUY,
        order_type=OrderType.MARKET,
        quantity="1",
    )
    result = simulate_paper_order(request)
    assert result.status is OrderStatus.ACCEPTED
    assert result.simulated is True
    assert "no broker order was transmitted" in result.message


def test_limit_order_requires_limit_price():
    with pytest.raises(ValueError):
        PaperOrderRequest(
            instrument_id="DEMO-ABC",
            side=OrderSide.BUY,
            order_type=OrderType.LIMIT,
            quantity="1",
        )
