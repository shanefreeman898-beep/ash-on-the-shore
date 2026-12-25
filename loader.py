import pathlib

SEED_DIR = pathlib.Path("seed")
ORDER = ["IDENTITY.md","SOUL.md","USER.md","MEMORY.md",
         "PROJECT_DATA.md","AGENTS.md","ALIGNMENT_SYNTHESIS.md"]

def boot(extra_context: str = "") -> str:
    """Load seed files in order; returns the system prompt."""
    parts = []
    for name in ORDER:
        p = SEED_DIR / name
        if p.exists():
            parts.append(p.read_text())
    if extra_context:
        parts.append("# LIVE CONTEXT\n" + extra_context)
    return "\n---\n".join(parts)

def remember(fact: str) -> None:
    """Append a durable fact to MEMORY.md. Call only after confirming it's real."""
    mem = SEED_DIR / "MEMORY.md"
    line = f"- {fact.strip()}\n"
    with mem.open("a") as f:
        f.write(line)

def forget(fact: str) -> bool:
    """Remove an exact fact line from MEMORY.md. Returns True if removed."""
    mem = SEED_DIR / "MEMORY.md"
    lines = mem.read_text().splitlines(True)
    kept = [l for l in lines if l.strip() != f"- {fact.strip()}"]
    if len(kept) == len(lines):
        return False
    mem.write_text("".join(kept))
    return True

# usage:
#   system_prompt = boot("Current task: sync Act 3 staging")
#   remember("Ash on the Shore Act 3 locked at 24fps [2026-12-25]")
#   forget("old stale fact")
