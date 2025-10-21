from mcp.server.fastmcp import FastMCP
import os

mcp = FastMCP("AI Sticky Notes")

NOTES_FILE = os.path.join(os.path.dirname(__file__), "notes.txt")

def ensure_file():
    if not os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, 'w') as f:
            f.write("")
            
            
@mcp.tool()
def add_note(note: str) -> str:
    """Add a sticky note."""
    ensure_file()
    with open(NOTES_FILE, 'a') as f:
        f.write(note + "\n")
    return "Note added."

@mcp.tool()
def read_notes() -> str:
    """Read all sticky notes."""
    ensure_file()
    with open(NOTES_FILE, 'r') as f:
        notes = f.read()
    return notes if notes else "No notes available."