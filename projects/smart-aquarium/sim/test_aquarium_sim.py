from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aquarium_sim import SensorReading, SmartAquariumController, run_demo_simulation  # noqa: E402


class SmartAquariumSimTests(unittest.TestCase):
    def test_thresholds_and_actuators(self) -> None:
        ctrl = SmartAquariumController()
        st = ctrl.step(SensorReading(temp_c=8.5, ph=7.0, turbidity=400, light=10), dt_sec=60)
        self.assertTrue(st.heater_on)
        self.assertTrue(st.light_on)
        self.assertFalse(st.buzzer_alarm)

        st_alarm = ctrl.step(SensorReading(temp_c=24.0, ph=9.5, turbidity=1200, light=80), dt_sec=60)
        self.assertFalse(st_alarm.heater_on)
        self.assertFalse(st_alarm.light_on)
        self.assertTrue(st_alarm.buzzer_alarm)
        self.assertTrue(st_alarm.water_change_active)

    def test_remote_mqtt_command_and_telemetry(self) -> None:
        ctrl = SmartAquariumController()
        handled = ctrl.apply_remote_command({"feed": True, "temp_min": 22.0})
        self.assertEqual(handled, ["feed", "temp_min"])
        r = SensorReading(temp_c=20.0, ph=7.1, turbidity=300, light=50)
        st = ctrl.step(r, dt_sec=60)
        self.assertTrue(st.feeder_active)
        self.assertTrue(st.heater_on)
        msg = ctrl.mqtt_telemetry(r)
        self.assertEqual(msg["params"]["Feeding"], 1)
        self.assertEqual(msg["params"]["Heater"], 1)

    def test_24h_closed_loop_simulation(self) -> None:
        summary = run_demo_simulation(24)
        self.assertEqual(summary["hours"], 24)
        self.assertGreaterEqual(summary["feeds_triggered"], 4)
        self.assertGreaterEqual(summary["water_changes_triggered"], 3)


if __name__ == "__main__":
    unittest.main()
