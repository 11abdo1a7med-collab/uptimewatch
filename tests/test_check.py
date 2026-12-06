from unittest.mock import Mock

import requests

import check


def test_load_sites(tmp_path):
    sites_file = tmp_path / "sites.txt"
    sites_file.write_text(
        "# Websites\nhttps://google.com\n\nhttps://github.com\n"
    )

    result = check.load_sites(sites_file)

    assert result == [
        "https://google.com",
        "https://github.com",
    ]


def test_check_site_up(monkeypatch):
    response = Mock()
    response.status_code = 200

    monkeypatch.setattr(check.requests, "get", lambda *args, **kwargs: response)

    result = check.check_site("https://google.com")

    assert result["status"] == "UP"
    assert result["status_code"] == 200


def test_check_site_down(monkeypatch):
    response = Mock()
    response.status_code = 500

    monkeypatch.setattr(check.requests, "get", lambda *args, **kwargs: response)

    result = check.check_site("https://example.com")

    assert result["status"] == "DOWN"
    assert result["status_code"] == 500


def test_check_site_connection_error(monkeypatch):
    def raise_error(*args, **kwargs):
        raise requests.exceptions.ConnectionError("Connection failed")

    monkeypatch.setattr(check.requests, "get", raise_error)

    result = check.check_site("https://example.com")

    assert result["status"] == "DOWN"
    assert result["status_code"] == "N/A"
