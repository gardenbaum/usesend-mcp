"""useSend analytics tools."""

from fastmcp import Context
from fastmcp.server.providers import LocalProvider
from mcp.types import ToolAnnotations

from usesend_mcp.components._common import compact, get_client
from usesend_mcp.errors import map_domain_errors
from usesend_mcp.formatting import ResponseFormat, format_response

provider = LocalProvider()


@provider.tool(
    annotations=ToolAnnotations(
        title="Email time series", readOnlyHint=True, idempotentHint=True, openWorldHint=True
    )
)
@map_domain_errors
async def usesend_email_time_series(
    ctx: Context,
    days: str | None = None,
    domain_id: str | None = None,
    response_format: ResponseFormat = "markdown",
) -> str:
    """Get email volume time series analytics.

    days is "7" or "30" (default 30); domain_id optionally filters to one domain.
    """
    params = compact(days=days, domain_id=domain_id)
    data = await get_client(ctx).request("GET", "/v1/analytics/email-time-series", params=params)
    return format_response(data, response_format)


@provider.tool(
    annotations=ToolAnnotations(
        title="Reputation metrics", readOnlyHint=True, idempotentHint=True, openWorldHint=True
    )
)
@map_domain_errors
async def usesend_reputation_metrics(
    ctx: Context, domain_id: str | None = None, response_format: ResponseFormat = "markdown"
) -> str:
    """Get sending reputation metrics (bounce/complaint rates), optionally for one domain."""
    params = compact(domain_id=domain_id)
    data = await get_client(ctx).request("GET", "/v1/analytics/reputation-metrics", params=params)
    return format_response(data, response_format)
