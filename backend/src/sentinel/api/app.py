"""SENTINEL HTTP API.

Route groups map onto the trust boundary:

- ``/auth``    -- obtain an auditor identity (M4)
- ``/audits``  -- run audits; authenticated, rate-limited, budget-checked (M1/M2/M4/M5)
- ``/ledger``  -- sealed reports and their status (M3)
- ``/verify``  -- PUBLIC. Independent verification, no authentication.

``/verify`` is deliberately unauthenticated. The point of a tamper-evident
ledger is that a skeptical reader can check a report without an account, without
our permission, and without trusting us -- gating it would defeat it.
"""

from __future__ import annotations

from fastapi import FastAPI

from sentinel.api.routes import audits, auth, ledger, verify


def create_app() -> FastAPI:
    app = FastAPI(
        title="SENTINEL",
        version="0.1.0",
        description=(
            "Independent trust verification for public-sector AI systems. "
            "Audits a target system using query access only -- no model "
            "internals, no training data."
        ),
    )

    app.include_router(auth.router)
    app.include_router(audits.router)
    app.include_router(ledger.router)
    app.include_router(verify.router)

    @app.get("/health", tags=["meta"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
