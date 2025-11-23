#def main():
#    print("Hello from expensetrackerv1!")


#if __name__ == "__main__":
 #   main()
import random

from fastmcp import FastMCP

mcp = FastMCP(name ="Demo Server")

@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
    return [random.randint(1,6 ) for _ in range(n_dice)]

@mcp.tool
def add_num(a:float,b:float) -> float:
    return a+b
if __name__ == "__main__":
    mcp.run()
