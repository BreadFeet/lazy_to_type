#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

import json
import os
import sys
import time

from pathlib import Path

import keyboard


BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"
DEFAULT_TEXT_PATH = BASE_DIR / "text_to_type.txt"


def log(message):
    print("[lazy-typer] {0}".format(message))


def running_in_venv():
    return sys.prefix != getattr(sys, "base_prefix", sys.prefix) or "VIRTUAL_ENV" in os.environ


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def load_text(path):
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def resolve_text_path(config):
    text_file = config.get("text_file", DEFAULT_TEXT_PATH.name)
    text_path = BASE_DIR / text_file
    if not text_path.exists():
        raise SystemExit("Text file not found: {0}".format(text_path))
    return text_path


def countdown(seconds):
    for remaining in range(seconds, 0, -1):
        print("Starting in {0}...".format(remaining))
        time.sleep(1)


def type_text(text, char_delay_ms, line_delay_ms):
    char_delay = max(char_delay_ms, 0) / 1000.0
    line_delay = max(line_delay_ms, 0) / 1000.0

    lines = text.splitlines(True)
    for line in lines:
        for char in line:
            keyboard.write(char)
            if char_delay:
                time.sleep(char_delay)
        if line_delay:
            time.sleep(line_delay)


def show_preview(config, text_path, text):
    preview_limit = config.get("preview_characters", 200)
    preview = text[:preview_limit].replace("\n", "\\n")
    start_hotkey = config.get("start_hotkey", "ctrl+alt+s")
    stop_hotkey = config.get("stop_hotkey", "ctrl+alt+q")

    print("")
    print("Text file : {0}".format(text_path.name))
    print("Length    : {0} chars".format(len(text)))
    print("Preview   : {0}".format(preview))
    print("")
    print("How to start:")
    print("1. Keep this program running.")
    print("2. Open the target app or website yourself.")
    print("3. Click the exact text box where typing should begin.")
    print("4. Press {0} in that app or browser.".format(start_hotkey))
    print("5. Press {0} to exit without typing.".format(stop_hotkey))
    print("")


def wait_for_hotkey(config):
    start_hotkey = config.get("start_hotkey", "ctrl+alt+s")
    stop_hotkey = config.get("stop_hotkey", "ctrl+alt+q")
    state = {"action": None}

    def trigger_start():
        if state["action"] is None:
            state["action"] = "start"
            log("Start hotkey detected")
            keyboard.clear_all_hotkeys()

    def trigger_stop():
        if state["action"] is None:
            state["action"] = "stop"
            log("Stop hotkey detected")
            keyboard.clear_all_hotkeys()

    log("Waiting for hotkey")
    log("Start: {0}".format(start_hotkey))
    log("Stop : {0}".format(stop_hotkey))
    log("If hotkeys do not fire, run the terminal as administrator once and test again.")
    keyboard.add_hotkey(start_hotkey, trigger_start, suppress=False)
    keyboard.add_hotkey(stop_hotkey, trigger_stop, suppress=False)

    while state["action"] is None:
        time.sleep(0.05)

    return state["action"]


def main():
    if not CONFIG_PATH.exists():
        raise SystemExit("config.json not found")

    if not running_in_venv():
        log("Warning: not running inside .venv")
        log("Recommended: use run_lazy_typer.bat so dependencies come from the local virtual environment")

    config = load_json(CONFIG_PATH)
    text_path = resolve_text_path(config)
    text = load_text(text_path)

    if not text:
        raise SystemExit("Text file is empty: {0}".format(text_path))

    if config.get("strip_trailing_newline", False):
        text = text.rstrip("\r\n")

    show_preview(config, text_path, text)

    action = wait_for_hotkey(config)
    if action != "start":
        log("Exited before typing")
        return

    countdown_seconds = int(config.get("countdown_seconds", 5))
    log("Keep focus on the target text box.")
    countdown(countdown_seconds)

    log("Typing started")
    type_text(
        text=text,
        char_delay_ms=int(config.get("typing_delay_ms", 35)),
        line_delay_ms=int(config.get("line_delay_ms", 150)),
    )
    log("Typing completed")

    if config.get("wait_before_exit_seconds", 0):
        time.sleep(float(config["wait_before_exit_seconds"]))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("")
        log("Stopped by user")
        sys.exit(1)
