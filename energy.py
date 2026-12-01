"""
energy.py

Energy-conservation and kinematics helpers for analyzing a roller-coaster
style track made of hills and loops, given measured heights/diameters
and timing data (the kind collected from a physical scale model).
"""

from dataclasses import dataclass

G = 9.81  # m/s^2


@dataclass
class TrackPoint:
    """A labeled point on the track with a known height above a reference datum."""
    name: str
    height_m: float


def velocity_from_energy_conservation(start: TrackPoint, end: TrackPoint,
                                       v_start: float = 0.0,
                                       friction_loss_j_per_kg: float = 0.0) -> float:
    """
    Compute speed at `end` using energy conservation between two track points,
    given a starting speed at `start` and an optional friction loss term
    (in J/kg, i.e. already divided by mass so it cancels out of the energy balance).

    v_end^2 = v_start^2 + 2*g*(h_start - h_end) - 2*friction_loss_j_per_kg

    Returns 0.0 (not a negative/complex result) if the computed value would be
    negative, which signals the cart cannot physically reach that point with
    the given losses.
    """
    delta_h = start.height_m - end.height_m
    v_end_sq = v_start ** 2 + 2 * G * delta_h - 2 * friction_loss_j_per_kg
    if v_end_sq < 0:
        return 0.0
    return v_end_sq ** 0.5


def velocity_from_timing(distance_m: float, time_s: float) -> float:
    """
    Average speed over a short measured section, e.g. a marked segment of
    the physical model (distance / time). This approximates instantaneous
    speed at the midpoint of the segment when the segment is short.
    """
    if time_s <= 0:
        raise ValueError("time_s must be positive")
    return distance_m / time_s


def min_speed_for_loop(radius_m: float, g: float = G) -> float:
    """
    Minimum speed at the TOP of a vertical circular loop for the cart to
    maintain contact with the track (normal force >= 0):

        v_min = sqrt(g * r)
    """
    return (g * radius_m) ** 0.5
