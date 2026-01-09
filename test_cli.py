from unittest.mock import patch
from cli.tracker import list_books

@patch("requests.get")
def test_cli_list(mock_get):
    mock_get.return_value.json.return_value = [
        {"id":1,"title":"Test","author":"A","status":"planned"}
    ]
    list_books()
