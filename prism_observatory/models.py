from fastapi import APIRouter, Query

router = APIRouter(prefix="/api", tags=["models"])


@router.get("/models", include_in_schema=True)
async def list_models(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    sort: str | None = Query(None, description="Sort field"),
    status: str | None = Query(None, description="Filter by model status"),
):
    """Return a paginated list of available models."""
    # Base model data - in a real app this would come from a registry
    all_models = [
        {"id": "unsloth/Llama-3.2-1B", "name": "Llama 3.2 1B", "status": "available"},
        {"id": "unsloth/Llama-3.2-3B", "name": "Llama 3.2 3B", "status": "available"},
        {"id": "unsloth/Llama-3.1-8B", "name": "Llama 3.1 8B", "status": "available"},
        {"id": "unsloth/Gemma-2-9B", "name": "Gemma 2 9B", "status": "available"},
        {"id": "unsloth/Phi-3-mini-4k", "name": "Phi-3 mini 4k", "status": "available"},
        {"id": "unsloth/CodeGemma-2B", "name": "CodeGemma 2B", "status": "available"},
        {"id": "unsloth/CodeGemma-7B", "name": "CodeGemma 7B", "status": "available"},
        {"id": "unsloth/DeepSeek-Coder-V2", "name": "DeepSeek Coder V2", "status": "available"},
        {"id": "unsloth/FLUX.1-schnell", "name": "FLUX.1 schnell", "status": "available"},
        {"id": "unsloth/FLUX.1-dev", "name": "FLUX.1 dev", "status": "available"},
    ]

    # Apply status filter
    filtered = all_models
    if status:
        filtered = [m for m in filtered if m["status"] == status]

    # Apply sorting
    if sort and sort in {"id", "name", "status"}:
        filtered = sorted(filtered, key=lambda m: m[sort])

    # Apply pagination
    total = len(filtered)
    offset = (page - 1) * page_size
    paginated = filtered[offset : offset + page_size]

    return {
        "models": paginated,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size,
    }
