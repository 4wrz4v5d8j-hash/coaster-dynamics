"""
loop_analysis.py

Centripetal force / g-force calculations for the loop sections of the track.
"""

from dataclasses import dataclass
from .energy import G


@dataclass
class Loop:
    """A circular loop section, defined by its (possibly averaged) radius."""
    name: str
    radius_m: float


def centripetal_acceleration(v_m_s: float, radius_m: float) -> float:
    """a_c = v^2 / r"""
    return (v_m_s ** 2) / radius_m


def normal_force_at_loop_top(mass_kg: float, v_m_s: float, radius_m: float,
                              g: float = G) -> float:
    """
    FBD at the TOP of a vertical loop: both gravity (mg, downward) and the
    track's normal force (N, downward, since the cart is on the inside of
    the loop) point toward the center, providing centripetal force.

        N + m*g = m*v^2/r
        N = m*(v^2/r - g)

    A negative result means the required centripetal force is less than
    gravity alone -- i.e. the cart would lose contact with the track.
    """
    return mass_kg * (centripetal_acceleration(v_m_s, radius_m) - g)


def normal_force_at_loop_bottom(mass_kg: float, v_m_s: float, radius_m: float,
                                 g: float = G) -> float:
    """
    FBD at the BOTTOM of a vertical loop: normal force acts upward (toward
    the center), gravity acts downward (away from the center):

        N - m*g = m*v^2/r
        N = m*(v^2/r + g)
    """
    return mass_kg * (centripetal_acceleration(v_m_s, radius_m) + g)


def g_force(v_m_s: float, radius_m: float, g: float = G) -> float:
    """Centripetal acceleration expressed in units of g (common 'g-force' figure)."""
    return centripetal_acceleration(v_m_s, radius_m) / g
