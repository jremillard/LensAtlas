"""Zoom lens, 11 elements, 28.98 to 48.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d21
    1: (31.44, 37.53806),
    2: (14.2, 43.3764),
    3: (0.83, 50.92449),
}


def rows(d8, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (140.081, 4.3, 1.804),  # 1
        (500.83, 0.1, None),
        (101.646, 2.3, 1.79952),
        (22.962, 10.94, None),
        (-149.484, 1.91, 1.61272),  # 5
        (40.481, 1.21, None),
        (36.257, 4.5, 1.8044),
        (1331.308, d8, None),
        (51.611, 2.8, 1.6968),
        (-159.305, 2.7, None),  # 10
        (31.441, 6.94, 1.6968),
        (-30.955, 3.37, 1.7432),
        (-124.705, 2.7, None),
        (-37.439, 1.93, 1.7495),
        (35.264, 1.5, None),  # 15
        (190.522, 1.93, 1.80518),
        (39.912, 1.79, None),
        (-62.347, 2.59, 1.6779),
        (-32.103, 0.19, None),
        (115.799, 3.18, 1.51633),  # 20
        (-26.387, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4603948A/embodiment-3")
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
print(json.dumps(out))
