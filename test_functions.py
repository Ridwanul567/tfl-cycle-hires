import pytest
from functions import rename_column


def test_rename_column_simple():
    example = 'Old Street'
    result = rename_column(example)
    assert result == 'old_street'


def test_rename_column_brackets():
    example = 'Old Street (GB)'
    result = rename_column(example)
    assert result == 'old_street_gb'
