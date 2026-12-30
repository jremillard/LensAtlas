"""Zoom projection lens, 12 elements, 28.72 to 37.33 mm, f/1.7 to 2. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12, d15, d17, d22, d26
    1: (7.63, 7.0, 4.63, 9.61, 0.5, 2.081357),
    2: (3.84, 3.48, 6.43, 9.36, 6.26, 2.078257),
    3: (1.25, 0.56, 8.27, 8.41, 10.88, 2.080128),
}


def rows(d8, d12, d15, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (103.443, 3.95, 1.65844),  # 1
        (-198.67, 0.2, None),
        (56.005, 1.6, 1.60311),
        (22.347, 7.31, None),
        (-47.442, 1.35, 1.60311),  # 5
        (47.44, 3.33, None),
        (54.581, 2.2, 1.834),
        (148.252, d8, None),
        (178.059, 2.75, 1.834),
        (-61.361, 0.87, None),  # 10
        (-35.362, 1.1, 1.80518),
        (-58.191, d12, None),
        (35.764, 3.9, 1.72),
        (-136.966, 3.07, None),
        (INF, d15, None),  # 15
        (246.837, 0.95, 1.51633),
        (25.711, d17, None),
        (-18.152, 1.3, 1.80518),
        (59.405, 7.55, 1.62299),
        (-23.278, 0.2, None),  # 20
        (-1443.492, 4.5, 1.72),
        (-43.052, d22, None),
        (56.559, 5.15, 1.7859),
        (-226.806, 7.47, None),
        (INF, 41.5, 1.62299),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633436B2/embodiment-6")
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
