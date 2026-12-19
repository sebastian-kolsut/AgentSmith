import mcp

from mcp.server import MCPServer
from typing import List


@mcp.tool()
def run_tests(code: str, test_list: List[str]) -> str:
    ...


mbpp_server = MCPServer("mbpp-tools", version="0.1.0")
