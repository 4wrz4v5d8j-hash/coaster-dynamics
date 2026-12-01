import math
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from coaster_dynamics import (
    TrackPoint,
    velocity_from_energy_conservation,
    velocity_from_timing,
    min_speed_for_loop,
    normal_force_at_loop_top,
    normal_force_at_loop_bottom,
    g_force,
    normal_force_at_crest,
    liftoff_speed,
    G,
)


def test_free_fall_energy_conservation():
    top = TrackPoint("top", 1.0)
    bottom = TrackPoint("bottom", 0.0)
    v = velocity_from_energy_conservation(top, bottom, v_start=0.0)
    expected = math.sqrt(2 * G * 1.0)
    assert math.isclose(v, expected, rel_tol=1e-9)


def test_energy_conservation_cannot_go_negative():
    # Going "uphill" beyond available energy should clamp to 0, not error.
    low = TrackPoint("low", 0.0)
    high = TrackPoint("high", 5.0)
    v = velocity_from_energy_conservation(low, high, v_start=0.1)
    assert v == 0.0


def test_velocity_from_timing():
    v = velocity_from_timing(distance_m=0.10, time_s=0.06)
    assert math.isclose(v, 0.10 / 0.06, rel_tol=1e-9)


def test_velocity_from_timing_rejects_nonpositive_time():
    try:
        velocity_from_timing(1.0, 0.0)
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_min_speed_for_loop_matches_liftoff_speed():
    # At the loop top, min speed to maintain contact equals the crest
    # lift-off speed for the same radius (same physics: N=0 condition).
    r = 0.12625
    assert math.isclose(min_speed_for_loop(r), liftoff_speed(r), rel_tol=1e-9)


def test_normal_force_at_loop_top_can_go_negative():
    # Too slow at the top of a loop -> required force is less than gravity
    # alone -> cart loses contact -> negative "normal force".
    r = 0.12625
    v_too_slow = 0.5 * min_speed_for_loop(r)
    N = normal_force_at_loop_top(mass_kg=0.085, v_m_s=v_too_slow, radius_m=r)
    assert N < 0


def test_loop_bottom_force_exceeds_weight():
    r = 0.12625
    mass = 0.085
    v = 1.5
    N_bottom = normal_force_at_loop_bottom(mass, v, r)
    assert N_bottom > mass * G


def test_g_force_matches_manual_calc():
    v, r = 2.0, 0.1
    expected = (v ** 2 / r) / G
    assert math.isclose(g_force(v, r), expected, rel_tol=1e-9)


def test_crest_normal_force_decreases_with_speed():
    r = 0.39
    mass = 0.085
    N_slow = normal_force_at_crest(mass, 0.5, r)
    N_fast = normal_force_at_crest(mass, 1.5, r)
    assert N_fast < N_slow
