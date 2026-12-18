"""Data Functions"""
from pyspark.sql import functions as F
import pyspark.sql.connect.dataframe

def rename_column(name: str) -> str:
    """Renames column name to consistent standard."""
    new_name = name.lower().strip()
    new_name = new_name.replace(' ', '_')
    new_name = new_name.replace('(', '')
    new_name = new_name.replace(')', '')
    return new_name



