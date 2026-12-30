"""Zoom lens, 15 elements, 51.44 to 194.05 mm, f/2.91 to 4.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d27
    1: (2.64, 40.44, 22.38, 39.85465),
    2: (15.16, 26.33, 13.68, 50.50172),
    3: (25.55, 13.95, 7.12, 59.44183),
    4: (30.45, 3.75, 1.01, 71.69463),
}


def rows(d5, d10, d15, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (76.881, 3.0, 1.805),  # 1
        (48.966, 12.25, 1.487),
        (-164.561, 0.21, None),
        (45.744, 3.5, 1.517),
        (64.414, d5, None),  # 5
        (230.226, 1.5, 1.713),
        (32.025, 5.2, None),
        (-39.59, 1.5, 1.773),
        (36.704, 5.0, 1.847),
        (-235.177, d10, None),  # 10
        (-166.537, 2.8, 1.785),
        (-72.127, 0.2, None),
        (46.928, 7.3, 1.487),
        (-50.494, 1.5, 1.785),
        (526.365, d15, None),  # 15
        (64.334, 4.2, 1.487),
        (-211.416, 0.2, None),
        (29.665, 5.45, 1.487),
        (76.428, 9.37, None),
        (26.516, 2.0, 1.847),  # 20
        (19.733, 6.68, None),
        (64.036, 5.2, 1.487),
        (-30.409, 1.28, None),
        (-25.289, 1.2, 1.804),
        (52.13, 3.23, None),  # 25
        (67.262, 4.28, 1.805),
        (-189.602, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4462664A/table-xxv")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
