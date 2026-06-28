import json
import unittest
from datetime import datetime, timezone


def convertFromFormat1(jsonObject):
    """
    IMPLEMENT: Convert format1 to unified format.

    Format1 uses:
    - flat location string: "country/city/area/factory/section"
    - operationStatus for status
    - temp for temperature
    - timestamp already in milliseconds (int)
    """
    location_parts = jsonObject["location"].split("/")

    return {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": jsonObject["timestamp"],  # already ms epoch
        "location": {
            "country": location_parts[0],
            "city": location_parts[1],
            "area": location_parts[2],
            "factory": location_parts[3],
            "section": location_parts[4],
        },
        "data": {
            "status": jsonObject["operationStatus"],
            "temperature": jsonObject["temp"],
        },
    }


def convertFromFormat2(jsonObject):
    """
    IMPLEMENT: Convert format2 to unified format.

    Format2 uses:
    - nested device object with id/type
    - ISO 8601 timestamp string → must convert to ms epoch
    - separate country/city/area/factory/section fields
    - nested data object with status/temperature
    """
    # Convert ISO timestamp to milliseconds since epoch
    dt = datetime.fromisoformat(jsonObject["timestamp"].replace("Z", "+00:00"))
    timestamp_ms = int(dt.timestamp() * 1000)

    return {
        "deviceID": jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp": timestamp_ms,
        "location": {
            "country": jsonObject["country"],
            "city": jsonObject["city"],
            "area": jsonObject["area"],
            "factory": jsonObject["factory"],
            "section": jsonObject["section"],
        },
        "data": {
            "status": jsonObject["data"]["status"],
            "temperature": jsonObject["data"]["temperature"],
        },
    }


# ──────────────────────────────────────────────
# Unit Tests
# ──────────────────────────────────────────────

FORMAT1 = {
    "deviceID": "dh28dslkja",
    "deviceType": "LaserCutter",
    "timestamp": 1624445837783,
    "location": "japan/tokyo/keiyō-industrial-zone/daikibo-factory-meiyo/section-1",
    "operationStatus": "healthy",
    "temp": 22,
}

FORMAT2 = {
    "device": {"id": "dh28dslkja", "type": "LaserCutter"},
    "timestamp": "2021-06-23T10:57:17.783Z",
    "country": "japan",
    "city": "tokyo",
    "area": "keiyō-industrial-zone",
    "factory": "daikibo-factory-meiyo",
    "section": "section-1",
    "data": {"status": "healthy", "temperature": 22},
}

EXPECTED = {
    "deviceID": "dh28dslkja",
    "deviceType": "LaserCutter",
    "timestamp": 1624445837783,
    "location": {
        "country": "japan",
        "city": "tokyo",
        "area": "keiyō-industrial-zone",
        "factory": "daikibo-factory-meiyo",
        "section": "section-1",
    },
    "data": {"status": "healthy", "temperature": 22},
}


class TestConversions(unittest.TestCase):

    def test_format1_device_id(self):
        self.assertEqual(convertFromFormat1(FORMAT1)["deviceID"], EXPECTED["deviceID"])

    def test_format1_device_type(self):
        self.assertEqual(convertFromFormat1(FORMAT1)["deviceType"], EXPECTED["deviceType"])

    def test_format1_timestamp(self):
        self.assertEqual(convertFromFormat1(FORMAT1)["timestamp"], EXPECTED["timestamp"])

    def test_format1_location(self):
        self.assertEqual(convertFromFormat1(FORMAT1)["location"], EXPECTED["location"])

    def test_format1_data(self):
        self.assertEqual(convertFromFormat1(FORMAT1)["data"], EXPECTED["data"])

    def test_format1_full(self):
        self.assertEqual(convertFromFormat1(FORMAT1), EXPECTED)

    def test_format2_device_id(self):
        self.assertEqual(convertFromFormat2(FORMAT2)["deviceID"], EXPECTED["deviceID"])

    def test_format2_device_type(self):
        self.assertEqual(convertFromFormat2(FORMAT2)["deviceType"], EXPECTED["deviceType"])

    def test_format2_timestamp(self):
        self.assertEqual(convertFromFormat2(FORMAT2)["timestamp"], EXPECTED["timestamp"])

    def test_format2_location(self):
        self.assertEqual(convertFromFormat2(FORMAT2)["location"], EXPECTED["location"])

    def test_format2_data(self):
        self.assertEqual(convertFromFormat2(FORMAT2)["data"], EXPECTED["data"])

    def test_format2_full(self):
        self.assertEqual(convertFromFormat2(FORMAT2), EXPECTED)


if __name__ == "__main__":
    unittest.main(verbosity=2)