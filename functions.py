"""Data Functions"""


def rename_column(name: str) -> str:
    """Renames column name to consistent standard."""
    new_name = name.lower().strip()
    new_name = new_name.replace(' ', '_')
    return new_name


def add_file_path_column()
