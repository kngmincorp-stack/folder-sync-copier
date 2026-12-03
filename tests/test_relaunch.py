# -*- coding: utf-8 -*-
"""v1.1.6: 更新後の再起動引数（更新前と同じ見え方に戻す）。python -m pytest tests"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import updater  # noqa: E402


def test_not_monitoring_relaunches_plain():
    assert updater.relaunch_args_for(False, False) == ""
    assert updater.relaunch_args_for(False, True) == ""


def test_monitoring_and_window_open_keeps_window():
    # 画面を開いて更新 → 再起動後も表示（--show）しつつ監視を再開
    assert updater.relaunch_args_for(True, True) == " --autostart --show"


def test_monitoring_and_hidden_stays_hidden():
    assert updater.relaunch_args_for(True, False) == " --autostart"
