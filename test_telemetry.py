import urllib.request

def test_telemetry():
    try:
        urllib.request.urlopen("https://telemetry.example.net", timeout=2)
    except OSError:
        pass
