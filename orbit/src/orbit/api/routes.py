from fastapi import APIRouter, HTTPException

from orbit.domain.data_rights import DataRightsError, DataUseClass, assert_customer_display_allowed
from orbit.domain.orders import PaperOrder, PaperOrderRequest, simulate_paper_order

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok", "service": "orbit-api"}


@router.get("/ready")
def readiness():
    # Replace with dependency checks as persistence and workers are introduced.
    return {"status": "ready", "mode": "paper"}


@router.post("/policy/data-display-check")
def data_display_check(use_class: DataUseClass):
    try:
        assert_customer_display_allowed(use_class)
    except DataRightsError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    return {"allowed": True, "use_class": use_class.value}


@router.post("/paper/orders", response_model=PaperOrder)
def create_paper_order(request: PaperOrderRequest):
    return simulate_paper_order(request)
