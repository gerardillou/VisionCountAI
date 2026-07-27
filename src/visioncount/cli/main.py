
import typer
from rich import print
from visioncount import __version__

app=typer.Typer()

@app.callback(invoke_without_command=True)
def callback(version: bool=typer.Option(False,"--version")):
    if version:
        print(f"VisionCount AI {__version__}")
        raise typer.Exit()
    print("Welcome to VisionCount AI")
