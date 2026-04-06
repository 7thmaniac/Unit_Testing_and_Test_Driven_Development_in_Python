from unittest.mock import MagicMock
from testdoubles_examples.LineReader import readfromfile
from pytest import raises
import pytest
import os
import sys


@pytest.fixture(autouse=True)
def mock_open(monkeypatch):
    mock_file = MagicMock()
    mock_file.readline = MagicMock(return_value="test line")
    mock_open = MagicMock(return_value=mock_file)
    monkeypatch.setattr("builtins.open", mock_open)
    return mock_open

def test_returnscorrectstring(mock_open, monkeypatch):
    mock_exists = MagicMock(return_value=True)
    monkeypatch.setattr("os.path.exists", mock_exists)
    result = readfromfile("blah")
    mock_open.assert_called_once_with("blah", "r")
    assert result == "test line"

def test_throwsExceptionWithBadFile(mock_open, monkeypatch):
    mock_exists = MagicMock(return_value=False)
    monkeypatch.setattr("os.path.exists", mock_exists)
    with raises(Exception):
        result = readfromfile("blah")