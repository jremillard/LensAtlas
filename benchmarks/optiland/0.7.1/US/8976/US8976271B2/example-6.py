"""US8976271B2/example-6: zoom lens, 19 elements, 72.19 to 290.31 mm, f/4.28 to 5.94. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d19, d26, d34
    1: (72.19, 4.28, 16.68, 3.28, 25.74, 5.86, 18.36, 13.57, 42.58),
    2: (135.01, 4.75, 9.1, 32.82, 13.79, 23.88, 12.28, 11.99, 44.16),
    3: (290.31, 5.94, 4.26, 57.26, 1.08, 44.4, 4.46, 0.99, 55.16),
}


def rows(d5, d10, d16, d19, d26, d34):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (95.784, 6.02, (1.48749, 70.2)),  # 1
        (737.461, 0.18, None),
        (102.717, 2.1, (1.6134, 44.3)),
        (45.455, 9.1, (1.497, 81.5)),
        (2528.799, d5, None),  # 5
        (-165.094, 1.2, (1.83481, 42.7)),
        (55.232, 3.29, None),
        (-45.986, 1.2, (1.63854, 55.4)),
        (53.394, 2.97, (1.84666, 23.8)),
        (-414.048, d10, None),  # 10
        (344.048, 4.25, (1.497, 81.5)),
        (-42.005, 0.15, None),
        (66.804, 4.35, (1.58913, 61.1)),
        (-42.512, 1.2, (1.85026, 32.3)),
        (-264.354, 1.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-48.251, 1.2, (1.70154, 41.2)),
        (40.61, 3.94, (1.80518, 25.4)),
        (-169.835, d19, None),
        (-249.784, 2.8, (1.6968, 55.5)),  # 20
        (-83.232, 0.15, None),
        (181.284, 5.19, (1.60311, 60.6)),
        (-30.728, 1.25, (1.84666, 23.8)),
        (-127.921, 0.15, None),
        (99.327, 2.35, (1.7725, 49.6)),  # 25
        (-130.324, d26, None),
        (74.93, 1.2, (1.883, 40.8)),
        (29.783, 3.57, None),
        (-112.308, 2.85, (1.80518, 25.4)),
        (-31.068, 4.56, None),  # 30
        (-26.035, 1.25, (1.883, 40.8)),
        (INF, 2.75, None),
        (56.384, 3.69, (1.69895, 30.1)),
        (967.801, d34, None),
        (INF, 1.13, (1.51633, 64.2)),  # 35
        (INF, 0.2, None),
        (INF, 0.4, (1.51633, 64.2)),
        (INF, 0.41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8976271B2/example-6")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
