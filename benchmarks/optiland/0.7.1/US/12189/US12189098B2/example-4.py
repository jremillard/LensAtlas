"""US12189098B2/example-4: zoom lens, 13 elements, 94.36 to 147.42 mm, f/4.12 to 4.64. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d21, d23
    1: (94.36, 4.12, 6.46, 1.6, 16.56, 31.5, 17.22),
    2: (118.27, 4.63, 5.08, 8.78, 9.38, 20.15, 28.57),
    3: (147.42, 4.64, 4.06, 14.65, 3.51, 16.03, 32.69),
}


def rows(d7, d12, d21, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (173.951, 3.29, (1.497, 81.6)),  # 1
        (-173.951, 0.2, None),
        (36.009, 1.2, (1.76182, 26.5)),
        (31.126, 6.59, (1.497, 81.6)),
        (164.821, 22.99, None),  # 5
        (-369.147, 1.2, (1.69895, 30.1)),
        (49.265, d7, None),
        (28.138, 0.8, (1.5168, 64.2)),
        (24.125, 1.79, None),
        (-33.276, 0.7, (1.83481, 42.7)),  # 10
        (21.542, 1.39, (1.94594, 18)),
        (61.963, d12, None),
        (INF, 0.68, None),  # 13: stop
        (41.273, 3.99, (1.6968, 55.5)),
        (-36.994, 0.19, None),  # 15
        (31.334, 3.59, (1.62041, 60.3)),
        (-23.866, 0.8, (1.92286, 18.9)),
        (337.121, 4.0, None),
        (29.813, 2.47, (1.92286, 18.9)),
        (-23.865, 0.7, (1.90366, 31.3)),  # 20
        (17.305, d21, None),
        (-55.688, 2.7, (1.48749, 70.2)),
        (-27.644, d23, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12189098B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
