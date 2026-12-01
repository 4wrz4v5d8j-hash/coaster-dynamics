# coaster-dynamics

A small open-source Python library for analyzing the dynamics of a scale-model
roller coaster: hill free-body diagrams, loop forces, and g-forces, computed
from basic measured geometry (heights, radii) and timing data.

Built out of the **EN6903 Mechanical Fundamentals** roller coaster group
project at Bahrain Polytechnic, as a tool to turn hand-calculated FBD and
energy-conservation work into something reusable — for checking homework,
exploring "what if" track designs, or learning the underlying mechanics.

## Why this exists

Most students doing this kind of rigid-body dynamics coursework do the
calculations by hand or in a spreadsheet, one scenario at a time. Existing
software options are either too basic (plain formula sheets) or way overkill
(full FEA/physics-engine suites). This library sits in between: a small,
readable, well-commented set of physics functions a first- or second-year
student can actually read, trust, and extend.

## What it computes

- **Energy conservation** between two points on a track (with an optional
  friction-loss term) to get speed at any point
- **Speed from timing data** (distance / time over a measured section —
  the kind of data you collect by hand with a stopwatch and a physical model)
- **Hill crest / dip forces** (normal force, lift-off speed) via circular-arc
  free-body diagrams
- **Loop forces** (normal force at top/bottom, g-force) via centripetal
  force free-body diagrams
- **Minimum loop speed** required to maintain contact with the track

## Example

`examples/en6903_model.py` runs the library against the actual measured
data from the EN6903 group project (hill heights/diameters, loop radii,
cart mass, and Task 4.2 timing data):

```bash
pip install -r requirements.txt
PYTHONPATH=. python3 examples/en6903_model.py
```

Sample output:

```
Section A->B (v = 1.667 m/s):
    Normal force at loop TOP:      1.0363 N
    Normal force at loop BOTTOM:   2.7040 N
    G-force (centripetal, in g):   2.24 g
```

## Project status

Early / actively developed. Currently covers single-track energy
conservation and circular-arc FBDs (hills + loops). Planned next:

- [ ] Friction-loss modeling from measured velocity decay
- [ ] Full track profile input (CSV of height vs. position)
- [ ] Plotting of velocity/g-force vs. track position
- [ ] Unit tests covering edge cases (negative radicand, zero radius, etc.)

## Usage

```python
from coaster_dynamics import TrackPoint, velocity_from_energy_conservation

top = TrackPoint("hill_crest", height_m=0.41)
bottom = TrackPoint("ground", height_m=0.0)
v = velocity_from_energy_conservation(top, bottom, v_start=0.0)
print(f"{v:.2f} m/s")
```

## License

MIT — see `LICENSE`.

## Author

Mohammed Zare — first-year mechanical engineering student, building this
alongside coursework while working toward a structural/mechanical
engineering career in aerospace.
