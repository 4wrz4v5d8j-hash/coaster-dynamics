"""
en6903_model.py

Applies coaster_dynamics to the physical scale-model measurements from the
EN6903 Mechanical Fundamentals roller coaster group project.

Measured data (cm unless noted):
    h1 = 41, D1 = 78      -> first hill
    h2 = 24, D2 = 40      -> second feature
    D3 = 35.5, h3 = 31    -> third feature
    loop radii r1-r4 = 13, 13, 12, 12.5 (avg 12.625)
    cart mass = 0.04 kg, added mass = 0.09 kg, mass together = 0.085 kg
    Task 4.2 loop timings: A->B 0.06 s, C->D 0.10 s, E->F 0.07 s
    Task 4.2 loop distances: a-b 10 cm, c-d 14 cm, e-f 15 cm
    (friction neglected in Task 4.2 part (b))

NOTE: Treat the unit on "mass together" as kg to match the others; update
if your lab sheet specifies otherwise. Edit the constants below as your
measurements are refined.
"""

from coaster_dynamics import (
    TrackPoint,
    velocity_from_energy_conservation,
    velocity_from_timing,
    Loop,
    normal_force_at_loop_top,
    normal_force_at_loop_bottom,
    g_force,
    normal_force_at_crest,
    liftoff_speed,
    G,
)

CM_TO_M = 0.01

# --- Measured geometry (converted to meters) ---
h1, D1 = 41 * CM_TO_M, 78 * CM_TO_M
h2, D2 = 24 * CM_TO_M, 40 * CM_TO_M
D3, h3 = 35.5 * CM_TO_M, 31 * CM_TO_M
loop_radii_cm = [13, 13, 12, 12.5]
avg_loop_radius_m = (sum(loop_radii_cm) / len(loop_radii_cm)) * CM_TO_M

# --- Measured mass ---
mass_cart_kg = 0.04
mass_added_kg = 0.09
mass_together_kg = 0.085  # as recorded; double-check units against your lab sheet

# --- Task 4.2 timing data ---
timing_sections = {
    "A->B": {"time_s": 0.06, "distance_m": 10 * CM_TO_M},
    "C->D": {"time_s": 0.10, "distance_m": 14 * CM_TO_M},
    "E->F": {"time_s": 0.07, "distance_m": 15 * CM_TO_M},
}


def section(title: str) -> None:
    print(f"\n{'=' * 60}\n{title}\n{'=' * 60}")


def main() -> None:
    mass_kg = mass_together_kg

    section("Task 4.1 — Hill 1 crest (energy conservation, no friction)")
    top = TrackPoint("hill_1_top", h1)
    base = TrackPoint("ground", 0.0)
    v_base = velocity_from_energy_conservation(top, base, v_start=0.0)
    print(f"Hill 1 height: {h1:.3f} m")
    print(f"Speed at base (if starting from rest at top): {v_base:.3f} m/s")

    # Effective radius for the hill crest FBD: approximate using half the
    # hill's diameter measurement as the radius of curvature at the top.
    hill1_radius_m = D1 / 2
    N_crest = normal_force_at_crest(mass_kg, v_start_guess := 0.3, hill1_radius_m)
    v_lift = liftoff_speed(hill1_radius_m)
    print(f"Approx. radius of curvature at crest: {hill1_radius_m:.3f} m")
    print(f"Lift-off speed at this crest (N=0): {v_lift:.3f} m/s")
    print(f"Normal force at crest @ v={v_start_guess:.2f} m/s: {N_crest:.4f} N")

    section("Task 4.2 — Loop speeds from timing data")
    for label, data in timing_sections.items():
        v = velocity_from_timing(data["distance_m"], data["time_s"])
        print(f"{label}: distance={data['distance_m']*100:.1f} cm, "
              f"time={data['time_s']:.3f} s -> avg speed = {v:.3f} m/s")

    section("Task 4.2 — Loop forces (average loop radius, no friction)")
    loop = Loop("main_loop", avg_loop_radius_m)
    print(f"Average loop radius: {loop.radius_m:.4f} m "
          f"(from {loop_radii_cm} cm)")

    for label, data in timing_sections.items():
        v = velocity_from_timing(data["distance_m"], data["time_s"])
        N_top = normal_force_at_loop_top(mass_kg, v, loop.radius_m)
        N_bottom = normal_force_at_loop_bottom(mass_kg, v, loop.radius_m)
        gf = g_force(v, loop.radius_m)
        print(f"\n  Section {label} (v = {v:.3f} m/s):")
        print(f"    Normal force at loop TOP:    {N_top:8.4f} N"
              f"{'  <-- negative: cart would lose contact!' if N_top < 0 else ''}")
        print(f"    Normal force at loop BOTTOM: {N_bottom:8.4f} N")
        print(f"    G-force (centripetal, in g): {gf:6.2f} g")

    section("Summary")
    print(f"Mass used: {mass_kg} kg")
    print(f"Gravitational acceleration: {G} m/s^2")
    print("All forces computed assuming friction is neglected, "
          "per Task 4.2 part (b).")


if __name__ == "__main__":
    main()
