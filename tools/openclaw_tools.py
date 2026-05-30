import subprocess

def openclaw_run(prompt: str) -> str:
    result = subprocess.run(
        ["openclaw", "run", prompt],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()
