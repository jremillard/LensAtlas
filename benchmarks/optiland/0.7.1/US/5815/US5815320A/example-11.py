"""Zoom lens, 10 elements, 39 to 103.42 mm, f/3.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d5, d8, d13, d19
    1: (3.0, 2.5, 2.98, 11.82, 7.220561),
    2: (11.64, 4.65, 0.84, 0.72, 56.12712),
}


def rows(d4, d5, d8, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (98.66, 1.5, 1.84666),  # 1
        (57.57, 1.0, None),
        (22.81, 2.0, 1.48749),
        (90.45, d4, None),
        (INF, d5, None),  # 5
        (-13.55, 1.0, 1.51633),
        (10.22, 4.52, 1.58267),
        (-19.87, d8, None),
        (-80.16, 1.5, 1.51633),
        (-37.21, 0.12, None),  # 10
        (55.02, 4.4, 1.51633),
        (-10.11, 1.1, 1.84666),
        (-19.58, d13, None),
        (-45.42, 3.0, 1.84666),
        (-19.03, 0.12, None),  # 15
        (-26.61, 1.2, 1.6968),
        (181.75, 5.5, None),
        (-14.54, 1.5, 1.713),
        (-55.95, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-11")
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
print(json.dumps(out))
