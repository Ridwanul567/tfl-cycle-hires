"""Data Functions"""


def rename_column(name: str) -> str:
    """Renames column name to consistent standard."""
    new_name = name.lower().strip()
    new_name = new_name.replace(' ', '_')
    new_name = new_name.replace('(', '')
    new_name = new_name.replace(')', '')
    return new_name
