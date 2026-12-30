"""Zoom projection lens, 30.9 to 37.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20
    1: (8.8, 8.37, 1.02, 7.9, 0.65),
    2: (1.16, 7.57, 4.11, 7.02, 6.88),
}


def rows(d6, d11, d13, d15, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (50.696, 1.8, 1.585),  # 1
        (20.444, 8.07, None),
        (-115.739, 1.6, 1.524),
        (41.495, 0.47, None),
        (32.645, 3.41, 1.839),  # 5
        (67.728, d6, None),
        (49.413, 4.79, 1.839),
        (-195.99, 0.15, None),
        (46.529, 6.23, 1.839),
        (-38.652, 1.5, 1.854),  # 10
        (109.615, d11, None),
        (85.494, 2.74, 1.489),
        (-110.816, d13, None),
        (50.986, 1.0, 1.518),
        (19.862, d15, None),  # 15
        (-13.668, 1.35, 1.854),
        (83.143, 8.16, 1.605),
        (-20.398, 0.15, None),
        (-2553.024, 5.69, 1.839),
        (-41.401, d20, None),  # 20
        (97.125, 6.2, 1.839),
        (-85.514, 5.0, None),
        (INF, 30.03, 1.518),
        (INF, 2.863972, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7016118B2/example-3")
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
