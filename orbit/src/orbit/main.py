from fastapi import FastAPI

from orbit.api.routes import router
from orbit.config import get_settings

settings = get_settings()
app = FastAPI(
    title="ORBIT API",
    version="0.1.0",
    description="Global market research and paper-trading API. Live execution is not available.",
)
app.include_router(router, prefix=settings.orbit_api_prefix)


@app.get("/")
def root():
    return {
        "name": settings.orbit_service_name,
        "environment": settings.orbit_env,
        "execution_mode": settings.orbit_execution_mode,
        "live_execution_enabled": False,
    }
