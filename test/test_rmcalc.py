# SPDX-FileCopyrightText: 2026 Nitta Nanato
# SPDX-License-Identifier: BSD-3-Clause

import pytest
from rmcalc_ros2.rmcalc_node import calc_1rm, format_result


def test_calc_1rm_single_rep():
    assert calc_1rm(100.0, 1) == 100.0


def test_calc_1rm_multi_reps():
    assert calc_1rm(60.0, 10) == 75.0
    assert calc_1rm(80.0, 5) == 90.0


def test_calc_1rm_invalid():
    with pytest.raises(ValueError):
        calc_1rm(0.0, 10)
    with pytest.raises(ValueError):
        calc_1rm(60.0, 0)
    with pytest.raises(ValueError):
        calc_1rm(-10.0, 5)


def test_format_result():
    text = format_result(60.0, 10)
    assert '1RM: 75.0 kg' in text
    assert '筋力85%: 63.8 kg' in text
    assert '筋肥大75%: 56.2 kg' in text
    assert '持久力65%: 48.8 kg' in text
