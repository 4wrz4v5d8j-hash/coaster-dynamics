"""
hill_analysis.py

Free-body-diagram style force calculations for hill crests and dips,
treated as circular arcs of a given effective radius.
"""

from .energy import G


def normal_force_at_crest(mass_kg: float, v_m_s: float, radius_m: float,
                           g: float = G) -> float:
    """
    FBD at the TOP (crest) of a hill, modeled as a circular arc: gravity acts
    downward (toward center of curvature), normal force acts upward (away
    from center):

        m*g - N = m*v^2/r
        N = m*(g - v^2/r)

    N < 0 means the cart would fly off the track at the crest; the
    "lift-off" speed is v = sqrt(g*r).
    """
    return mass_kg * (g - (v_m_s ** 2) / radius_m)


def normal_force_at_dip(mass_kg: float, v_m_s: float, radius_m: float,
                         g: float = G) -> float:
    """
    FBD at the BOTTOM (dip) of a hill, modeled as a circular arc: both
    gravity and normal force act vertically, but the center of curvature is
    above the cart, so normal force must exceed weight to curve the path
    upward:

        N - m*g = m*v^2/r
        N = m*(g + v^2/r)
    """
    return mass_kg * (g + (v_m_s ** 2) / radius_m)


def liftoff_speed(radius_m: float, g: float = G) -> float:
    """Speed at a crest above which the cart loses contact with the track (N=0)."""
    return (g * radius_m) ** 0.5
