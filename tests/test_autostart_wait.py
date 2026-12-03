# -*- coding: utf-8 -*-
"""v1.1.6: 自動起動で監視元が1つも見えない時、再試行は続けつつ約2分で画面に出して知らせる。
Tk は使わない（App._start を偽オブジェクトで呼ぶ）。python -m pytest tests"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import main  # noqa: E402


class Pair:
    def __init__(self, src, ok):
        self.src, self.dst, self._ok = src, "D", ok

    def valid(self):
        return self._ok


class Engine:
    running = False

    def set_pairs(self, p):
        self.pairs = p

    def start(self):
        self.running = True


class Widget:
    def config(self, **k):
        pass


class Fake:
    AUTOSTART_RETRY_SEC = main.App.AUTOSTART_RETRY_SEC
    AUTOSTART_PARTIAL_AFTER = main.App.AUTOSTART_PARTIAL_AFTER

    def __init__(self, visible_after=None, hidden=True):
        self._autostart_tries = 0
        self.engine = Engine()
        self.hidden = hidden
        self.shown = 0
        self.logs = []
        self.scheduled = []
        self.calls = 0
        self._visible_after = visible_after
        self.start_btn = self.stop_btn = self.status_lbl = Widget()

    def _collect_pairs(self):
        self.calls += 1
        ok = self._visible_after is not None and self.calls >= self._visible_after
        return [Pair(r"W:\SIPS", ok), Pair("", False)]

    def _log(self, m):
        self.logs.append(m)

    def after(self, ms, fn):
        self.scheduled.append(fn)

    def state(self):
        return "withdrawn" if self.hidden else "normal"

    def _show_window(self):
        self.hidden = False
        self.shown += 1

    def _save_cfg(self):
        pass

    def _set_entries_state(self, s):
        pass

    def _start(self, autostart=False):
        return main.App._start(self, autostart=autostart)


def _run(f, steps):
    f._start(autostart=True)
    for _ in range(steps):
        if not f.scheduled:
            break
        f.scheduled.pop(0)()


def test_shows_window_after_about_two_minutes_and_keeps_retrying():
    f = Fake(visible_after=None)
    _run(f, main.App.AUTOSTART_PARTIAL_AFTER - 2)
    assert f.shown == 0 and f.hidden              # 2 分までは非表示のまま待つ
    _run_more = main.App.AUTOSTART_PARTIAL_AFTER + 5
    for _ in range(_run_more):
        f.scheduled.pop(0)()
    assert f.shown == 1                           # 1 回だけ知らせる
    assert f.scheduled                            # 再試行は続いている
    assert not f.engine.running


def test_network_drive_appears_later_starts_without_showing():
    f = Fake(visible_after=5)
    _run(f, 20)
    assert f.engine.running and f.shown == 0


def test_already_visible_window_is_not_reshown():
    f = Fake(visible_after=None, hidden=False)
    _run(f, main.App.AUTOSTART_PARTIAL_AFTER + 3)
    assert f.shown == 0
