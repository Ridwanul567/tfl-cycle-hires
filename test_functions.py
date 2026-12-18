import pytest
from functions import rename_column


def test_rename_column():
    example = 'Old Street'
    result = rename_column(example)
    assert result == 'old_street'
