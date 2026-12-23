"""Server composition tests."""

from fastmcp import Client, FastMCP
from fastmcp.client.transports import FastMCPTransport

from usesend_mcp import __version__


async def test_server_builds_and_lists_no_tools_yet(client: Client[FastMCPTransport]) -> None:
    tools = await client.list_tools()
    assert isinstance(tools, list)


def test_create_server_returns_fastmcp(server: FastMCP) -> None:
    assert isinstance(server, FastMCP)


def test_server_reports_its_own_version(server: FastMCP) -> None:
    assert server.version == __version__
