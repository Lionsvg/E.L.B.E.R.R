"""Run from the software/ directory: python -m unittest discover tests"""

import unittest

from brain_communication.commands import calculateLastByte, commands, device_addresses
from brain_communication.translator import translate


def packet(device: str, command: str, value: int) -> list[int]:
    buffer = [device_addresses[device], commands[command], value, 0x00]
    buffer[3] = calculateLastByte(buffer)
    return buffer


class TranslateTest(unittest.TestCase):
    def assert_translation(self, buffer: list[int], expected: str) -> None:
        self.assertEqual(translate(buffer), {"role": "system", "content": expected})

    def test_source_device(self):
        self.assert_translation(packet("ESP32", "status", 0x01), "ESP32 sent you status: ok")
        self.assert_translation(packet("STM32", "status", 0x01), "STM32 sent you status: ok")

    def test_unknown_source_device(self):
        self.assert_translation([0x99, 0x00, 0x01, 0x9A], "Unknown source sent you status: ok")

    def test_status_values(self):
        expected = {
            0x00: "initialized",
            0x01: "ok",
            0x02: "SPI error",
            0x03: "I2C error",
            0x04: "internal error",
            0x05: "invalid command",
            0x42: "unknown error",
        }
        for value, text in expected.items():
            with self.subTest(value=value):
                self.assert_translation(
                    packet("ESP32", "status", value), f"ESP32 sent you status: {text}"
                )

    def test_temperature(self):
        self.assert_translation(
            packet("ESP32", "temperature", 20),
            "ESP32 sent you skull temperature: 20 degrees celsius",
        )

    def test_skull_state_values(self):
        expected = {0x00: "unknown", 0x01: "closed", 0x02: "not stable", 0x03: "opened"}
        for value, text in expected.items():
            with self.subTest(value=value):
                self.assert_translation(
                    packet("ESP32", "skull_state", value), f"ESP32 sent you skull is: {text}"
                )

    def test_surrounding_ap(self):
        self.assert_translation(
            packet("ESP32", "surrounding_ap", 7),
            "ESP32 sent you there are 7 Wifi APs around you",
        )


if __name__ == "__main__":
    unittest.main()
