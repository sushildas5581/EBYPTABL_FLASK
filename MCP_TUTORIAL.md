# MCP (Model Context Protocol) Tutorial

## What is MCP?

**Model Context Protocol (MCP)** is an open protocol that standardizes how applications provide context to Large Language Models (LLMs). It enables LLMs to securely access data and tools from various sources.

### Key Concepts

1. **MCP Server**: Provides tools, resources, and prompts to clients
2. **MCP Client**: Connects to servers and uses their capabilities (like Claude Desktop, IDEs)
3. **Tools**: Functions that the LLM can call to perform actions
4. **Resources**: Data sources that the LLM can read from
5. **Prompts**: Pre-defined prompt templates

---

## Architecture

```
┌─────────────────┐
│   MCP Client    │  (Your Application/Claude Desktop)
│   (LLM Host)    │
└────────┬────────┘
         │
         │ MCP Protocol (JSON-RPC)
         │
┌────────▼────────┐
│   MCP Server    │  (Your Local Server)
│                 │
│  ┌───────────┐  │
│  │   Tools   │  │  (Functions LLM can call)
│  └───────────┘  │
│  ┌───────────┐  │
│  │ Resources │  │  (Data sources)
│  └───────────┘  │
│  ┌───────────┐  │
│  │  Prompts  │  │  (Templates)
│  └───────────┘  │
└─────────────────┘
```

---

## Our Example: Cube Calculator MCP Server

We'll create a simple MCP server that provides a tool to calculate the sum of cubes of two numbers.

**Formula**: cube_sum(a, b) = a³ + b³

---

## Project Structure

```
EBYPTABL/
├── mcp_example/
│   ├── server.py           # MCP Server implementation
│   ├── client_test.py      # Test client
│   ├── requirements.txt    # Python dependencies
│   └── README.md          # Setup instructions
└── MCP_TUTORIAL.md        # This file
```

---

## Step-by-Step Implementation

### Step 1: Install Dependencies

```bash
pip install mcp anthropic-mcp
```

### Step 2: Create MCP Server

The server will:
1. Define a tool called `calculate_cube_sum`
2. Accept two numbers as parameters
3. Return the sum of their cubes

### Step 3: Configure Claude Desktop (Optional)

To use with Claude Desktop, add to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "cube-calculator": {
      "command": "python",
      "args": ["C:/Users/SUSHILDAS/Desktop/Learning IBM/POC/EBYPTABL/mcp_example/server.py"]
    }
  }
}
```

**Config file location:**
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Linux: `~/.config/Claude/claude_desktop_config.json`

---

## How MCP Communication Works

### 1. Client Connects to Server
```
Client → Server: "Hello, what tools do you have?"
```

### 2. Server Lists Available Tools
```
Server → Client: "I have a tool called 'calculate_cube_sum'"
```

### 3. Client Calls Tool
```
Client → Server: "Please run calculate_cube_sum with a=3, b=4"
```

### 4. Server Executes and Returns Result
```
Server → Client: "Result: 91 (because 3³ + 4³ = 27 + 64 = 91)"
```

---

## MCP Protocol Details

MCP uses **JSON-RPC 2.0** over stdio (standard input/output).

### Tool Definition Format

```json
{
  "name": "calculate_cube_sum",
  "description": "Calculate the sum of cubes of two numbers",
  "inputSchema": {
    "type": "object",
    "properties": {
      "a": {
        "type": "number",
        "description": "First number"
      },
      "b": {
        "type": "number",
        "description": "Second number"
      }
    },
    "required": ["a", "b"]
  }
}
```

### Tool Call Request

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "calculate_cube_sum",
    "arguments": {
      "a": 3,
      "b": 4
    }
  }
}
```

### Tool Call Response

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "The sum of cubes is: 91\nCalculation: 3³ + 4³ = 27 + 64 = 91"
      }
    ]
  }
}
```

---

## Testing Your MCP Server

### Method 1: Using Test Client (Programmatic)

```bash
cd mcp_example
python client_test.py
```

### Method 2: Using MCP Inspector (Visual)

```bash
npx @modelcontextprotocol/inspector python server.py
```

This opens a web interface at `http://localhost:5173` where you can:
- See available tools
- Test tool calls
- View request/response logs

### Method 3: Using Claude Desktop

1. Configure `claude_desktop_config.json`
2. Restart Claude Desktop
3. Ask Claude: "What tools do you have?"
4. Ask Claude: "Calculate the sum of cubes of 3 and 4"

---

## Common MCP Server Capabilities

### 1. Tools (Functions)
```python
@server.tool()
async def my_tool(param1: str, param2: int) -> str:
    """Tool description"""
    return f"Result: {param1} {param2}"
```

### 2. Resources (Data)
```python
@server.resource("file://data.txt")
async def get_data() -> str:
    """Provide data to the LLM"""
    return "File contents here"
```

### 3. Prompts (Templates)
```python
@server.prompt()
async def my_prompt(topic: str) -> str:
    """Generate a prompt template"""
    return f"Write about {topic}"
```

---

## Advanced Features

### 1. Multiple Tools

```python
@server.tool()
async def add(a: float, b: float) -> float:
    return a + b

@server.tool()
async def multiply(a: float, b: float) -> float:
    return a * b

@server.tool()
async def cube_sum(a: float, b: float) -> float:
    return a**3 + b**3
```

### 2. Error Handling

```python
@server.tool()
async def safe_divide(a: float, b: float) -> str:
    try:
        if b == 0:
            return "Error: Cannot divide by zero"
        return str(a / b)
    except Exception as e:
        return f"Error: {str(e)}"
```

### 3. Async Operations

```python
import asyncio

@server.tool()
async def fetch_data(url: str) -> str:
    await asyncio.sleep(1)  # Simulate API call
    return f"Data from {url}"
```

---

## Security Considerations

1. **Input Validation**: Always validate tool parameters
2. **Rate Limiting**: Prevent abuse of expensive operations
3. **Sandboxing**: Limit file system and network access
4. **Authentication**: Use tokens for sensitive operations
5. **Logging**: Track all tool calls for audit

---

## Debugging Tips

### 1. Enable Logging

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 2. Test with MCP Inspector

```bash
npx @modelcontextprotocol/inspector python server.py
```

### 3. Check Server Output

The server logs to stderr, so you can see what's happening:

```bash
python server.py 2> debug.log
```

### 4. Validate JSON-RPC Messages

Use tools like `jq` to format and validate JSON:

```bash
echo '{"jsonrpc":"2.0","method":"tools/list"}' | python server.py | jq
```

---

## Real-World Use Cases

### 1. Database Query Tool
```python
@server.tool()
async def query_database(sql: str) -> str:
    # Execute SQL query
    # Return results
    pass
```

### 2. File System Access
```python
@server.tool()
async def read_file(path: str) -> str:
    with open(path, 'r') as f:
        return f.read()
```

### 3. API Integration
```python
@server.tool()
async def call_api(endpoint: str, method: str) -> str:
    # Make HTTP request
    # Return response
    pass
```

### 4. Code Execution
```python
@server.tool()
async def run_python(code: str) -> str:
    # Execute Python code safely
    # Return output
    pass
```

---

## Next Steps

1. **Run the example** - Follow the setup instructions
2. **Modify the tool** - Add more mathematical operations
3. **Add resources** - Provide data files to the LLM
4. **Create prompts** - Add prompt templates
5. **Deploy** - Make your server available to others

---

## Resources

- **MCP Specification**: https://spec.modelcontextprotocol.io/
- **Python SDK**: https://github.com/modelcontextprotocol/python-sdk
- **Examples**: https://github.com/modelcontextprotocol/servers
- **Inspector Tool**: https://github.com/modelcontextprotocol/inspector

---

*Created: April 5, 2026*  
*Example: Cube Sum Calculator MCP Server*