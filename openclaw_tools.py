import subprocess

def openclaw_run(prompt: str) -> str:
    """Call OpenClaw with a prompt and return its output."""
    try:
        result = subprocess.run(
            ["openclaw", "run", prompt],
            capture_output=True,
            text=True
        )
        out = result.stdout.strip()
        err = result.stderr.strip()
        return out if out else err if err else "[OpenClaw returned no output]"
    except Exception as e:
        return f"[OpenClaw error] {e}"
