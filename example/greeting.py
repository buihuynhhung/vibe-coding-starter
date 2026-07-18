"""Small example used by the Vibe Coding Starter walkthrough."""


def format_greeting(name: str) -> str:
    """Return a friendly greeting for a non-empty name."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("name must not be empty")
    return f"Hello, {cleaned_name}!"
