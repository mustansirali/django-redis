from django.http import JsonResponse

SEARCH_TERMS = (
    "Redis Caching",
    "Django REST Framework",
    "Time Series Data",
    "Geospatial Queries",
    "Vector Similarity",
    "Streaming Ingestion",
)


def search(request):
    """Return simple case-insensitive substring search results."""
    query = (request.GET.get("q") or "").strip()
    if not query:
        return JsonResponse(
            {"error": "Query parameter 'q' is required."},
            status=400,
        )

    limit_raw = request.GET.get("limit", "5")
    try:
        limit = int(limit_raw)
    except (TypeError, ValueError):
        return JsonResponse(
            {"error": "Query parameter 'limit' must be an integer."},
            status=400,
        )

    if limit < 1 or limit > 50:
        return JsonResponse(
            {"error": "Query parameter 'limit' must be between 1 and 50."},
            status=400,
        )

    lowered_query = query.lower()
    matches = [term for term in SEARCH_TERMS if lowered_query in term.lower()]
    limited_matches = matches[:limit]
    return JsonResponse(
        {
            "query": query,
            "count": len(limited_matches),
            "results": limited_matches,
        }
    )
