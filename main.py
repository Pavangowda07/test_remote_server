import random
from fastmcp import FastMCP

mcp = FastMCP("DemoRandomServer")


@mcp.tool()
def random_number(min_val: int = 1, max_val: int = 100) -> dict:
    """Generate a random integer between min_val and max_val (inclusive)."""
    if min_val > max_val:
        return {
            "status": "error",
            "message": f"min_val ({min_val}) cannot be greater than max_val ({max_val}).",
        }
    value = random.randint(min_val, max_val)
    return {
        "status": "success",
        "min": min_val,
        "max": max_val,
        "result": value,
    }


@mcp.tool()
def roll_dice(sides: int = 6, count: int = 1) -> dict:
    """Roll one or more dice with the specified number of sides."""
    if sides < 2:
        return {"status": "error", "message": "Dice must have at least 2 sides."}
    if count < 1 or count > 100:
        return {"status": "error", "message": "Count must be between 1 and 100."}

    rolls = [random.randint(1, sides) for _ in range(count)]
    return {
        "status": "success",
        "sides": sides,
        "count": count,
        "rolls": rolls,
        "total": sum(rolls),
    }


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
