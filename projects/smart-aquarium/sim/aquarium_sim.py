#!/usr/bin/env python3
"""Host-side digital twin & MQTT telemetry simulator for the STM32F103 smart-aquarium firmware.

Mirrors the exact threshold rules and timers from firmware/User/main.c so control logic
and MQTT payloads can be tested and demonstrated on any PC without Keil or hardware.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass


@dataclass
class Thresholds:
    temp_min: float = 10.0
    temp_max: float = 35.0
    ph_min: float = 3.0       # firmware Ph_min = 300 (x100)
    ph_max: float = 9.0       # firmware Ph_max = 900 (x100)
    turbidity_max: int = 1000  # firmware TurSetMax = 1000
    light_min: int = 25       # firmware setLightValue = 25
    feed_interval_sec: int = 5 * 3600
    water_interval_sec: int = 8 * 3600


@dataclass
class SensorReading:
    temp_c: float
    ph: float
    turbidity: int
    light: int


@dataclass
class ActuatorState:
    heater_on: bool = False
    light_on: bool = False
    buzzer_alarm: bool = False
    water_change_active: bool = False
    feeder_active: bool = False


class SmartAquariumController:
    def __init__(self, thresholds: Thresholds | None = None) -> None:
        self.cfg = thresholds or Thresholds()
        self.feed_elapsed = 0
        self.water_elapsed = 0
        self.remote_feed_pending = False
        self.remote_water_pending = False
        self.state = ActuatorState()

    def apply_remote_command(self, payload: dict) -> list[str]:
        handled: list[str] = []
        if payload.get("feed") in (1, True, "1"):
            self.remote_feed_pending = True
            handled.append("feed")
        if payload.get("water_change") in (1, True, "1"):
            self.remote_water_pending = True
            handled.append("water_change")
        if "temp_min" in payload:
            self.cfg.temp_min = float(payload["temp_min"])
            handled.append("temp_min")
        if "light_min" in payload:
            self.cfg.light_min = int(payload["light_min"])
            handled.append("light_min")
        return handled

    def step(self, reading: SensorReading, dt_sec: int = 60) -> ActuatorState:
        self.feed_elapsed += dt_sec
        self.water_elapsed += dt_sec

        heater_on = reading.temp_c < self.cfg.temp_min
        light_on = reading.light < self.cfg.light_min
        ph_out = reading.ph < self.cfg.ph_min or reading.ph > self.cfg.ph_max
        turb_high = reading.turbidity > self.cfg.turbidity_max
        temp_high = reading.temp_c > self.cfg.temp_max
        buzzer_alarm = ph_out or turb_high or temp_high

        feeder_active = self.remote_feed_pending or (self.feed_elapsed >= self.cfg.feed_interval_sec)
        if feeder_active:
            self.feed_elapsed = 0
            self.remote_feed_pending = False

        water_change_active = (
            self.remote_water_pending
            or turb_high
            or (self.water_elapsed >= self.cfg.water_interval_sec)
        )
        if water_change_active:
            self.water_elapsed = 0
            self.remote_water_pending = False

        self.state = ActuatorState(
            heater_on=heater_on,
            light_on=light_on,
            buzzer_alarm=buzzer_alarm,
            water_change_active=water_change_active,
            feeder_active=feeder_active,
        )
        return self.state

    def mqtt_telemetry(self, reading: SensorReading) -> dict:
        return {
            "method": "thing.event.property.post",
            "params": {
                "Temperature": round(reading.temp_c, 2),
                "PH": round(reading.ph, 2),
                "Turbidity": int(reading.turbidity),
                "Light": int(reading.light),
                "Heater": int(self.state.heater_on),
                "Lamp": int(self.state.light_on),
                "Alarm": int(self.state.buzzer_alarm),
                "Feeding": int(self.state.feeder_active),
                "WaterChange": int(self.state.water_change_active),
            },
        }


def run_demo_simulation(hours: int = 24) -> dict:
    ctrl = SmartAquariumController()
    temp, ph, turb = 18.0, 7.2, 320
    feeds = 0
    water_changes = 0
    alarms = 0
    last_msg = {}
    for h in range(hours):
        light = 60 if 7 <= (h % 24) <= 19 else 10
        temp = max(8.0, temp - (0.6 if light < 25 else 0.1))
        turb += 95
        reading = SensorReading(temp_c=temp, ph=ph, turbidity=turb, light=light)
        st = ctrl.step(reading, dt_sec=3600)
        if st.heater_on:
            temp += 3.0
        if st.water_change_active:
            water_changes += 1
            turb = 260
        if st.feeder_active:
            feeds += 1
        if st.buzzer_alarm:
            alarms += 1
        last_msg = ctrl.mqtt_telemetry(reading)
    return {
        "hours": hours,
        "feeds_triggered": feeds,
        "water_changes_triggered": water_changes,
        "alarms_triggered": alarms,
        "final_state": asdict(ctrl.state),
        "sample_mqtt_payload": last_msg,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="STM32 Smart Aquarium host-side simulator")
    ap.add_argument("--hours", type=int, default=24)
    args = ap.parse_args(argv)
    print(json.dumps(run_demo_simulation(args.hours), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
