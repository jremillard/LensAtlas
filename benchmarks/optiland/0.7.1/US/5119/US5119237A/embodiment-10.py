"""Zoom lens, 11 elements, 6.181 to 34.916 mm, f/2 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d8, d9, d17, d25
    1: (1.1, 18.259, 8.307, 1.0, 2.227915),
    2: (12.039, 7.32, 5.967, 3.34, 2.227859),
    3: (18.359, 1.0, 1.509, 7.798, 2.227997),
}


def rows(d3, d8, d9, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (27.4156, 1.2, 1.84666),  # 1
        (17.5554, 3.7, 1.72916),
        (299.8897, d3, None),
        (-328.5711, 0.8, 1.834),
        (8.7329, 1.98, None),  # 5
        (-11.3687, 0.7, 1.72342),
        (10.0021, 2.8, 1.84666),
        (-23.3617, d8, None),
        (INF, d9, None),
        (23.3201, 2.7, 1.65844),  # 10
        (-20.0228, 0.15, None),
        (11.2746, 2.9, 1.58904),
        (-167.1643, 0.46, None),
        (-21.8933, 6.0, 1.80518),
        (10.7636, 0.22, None),  # 15
        (14.0734, 2.8, 1.58904),
        (-15.8124, d17, None),
        (83.1097, 1.0, 1.801),
        (5.7463, 0.34, None),
        (7.6305, 2.8, 1.5927),  # 20
        (-22.3407, 1.0, None),
        (INF, 2.0, 1.51633),
        (INF, 1.0, None),
        (INF, 0.6, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5119237A/embodiment-10")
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
