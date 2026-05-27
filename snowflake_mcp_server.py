import json
import os
import snowflake.connector
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

SNOWFLAKE_CONFIG = {
    'account':   os.environ['SNOWFLAKE_ACCOUNT'],
    'user':      os.environ['SNOWFLAKE_USER'],
    'password':  os.environ['SNOWFLAKE_PASSWORD'],
    'warehouse': os.environ.get('SNOWFLAKE_WAREHOUSE', 'COMPUTE_WH'),
    'database':  os.environ.get('SNOWFLAKE_DATABASE', 'COURSES'),
    'schema':    os.environ.get('SNOWFLAKE_SCHEMA', 'SCH_TEROR'),
}

server = Server("snowflake-mcp-server")


def get_connection():
    return snowflake.connector.connect(**SNOWFLAKE_CONFIG)


@server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="execute_query",
            description="Execute a SQL query against the Snowflake database and return results as JSON.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "SQL query to execute"
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="list_tables",
            description="List all tables in the current schema.",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="describe_table",
            description="Describe the columns of a table.",
            inputSchema={
                "type": "object",
                "properties": {
                    "table_name": {
                        "type": "string",
                        "description": "Name of the table to describe"
                    }
                },
                "required": ["table_name"]
            }
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        if name == "execute_query":
            cursor.execute(arguments["query"])
            columns = [desc[0] for desc in cursor.description] if cursor.description else []
            rows = cursor.fetchall()
            data = [dict(zip(columns, row)) for row in rows]
            text = json.dumps(data, default=str)

        elif name == "list_tables":
            cursor.execute(
                "SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES "
                "WHERE TABLE_SCHEMA = CURRENT_SCHEMA() ORDER BY TABLE_NAME"
            )
            tables = [row[0] for row in cursor.fetchall()]
            text = json.dumps(tables)

        elif name == "describe_table":
            cursor.execute(f"DESCRIBE TABLE {arguments['table_name']}")
            columns = [desc[0] for desc in cursor.description] if cursor.description else []
            rows = cursor.fetchall()
            data = [dict(zip(columns, row)) for row in rows]
            text = json.dumps(data, default=str)

        else:
            text = f"Unknown tool: {name}"

        cursor.close()
        conn.close()
        return [TextContent(type="text", text=text)]

    except Exception as e:
        return [TextContent(type="text", text=f"Error: {e}")]


async def main():
    from mcp.server.models import InitializationOptions
    from mcp.server import NotificationOptions
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="snowflake-mcp-server",
                server_version="0.1.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
