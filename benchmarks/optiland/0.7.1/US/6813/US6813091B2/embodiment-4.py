"""Zoom lens, 7 elements, 1 to 2 mm, f/3.26 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (1.44, 0.37, 0.57, 0.127982),
    2: (0.91, 1.1, 0.37, 0.130547),
    3: (0.33, 1.87, 0.18, 0.132251),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (2.064, 0.1, 1.603112),  # 1
        (1.126, 0.31, None),
        (11.174, 0.08, 1.48749),
        (1.088, 0.19, None),
        (1.042, 0.21, 1.834),  # 5
        (1.502, d6, None),
        (INF, 0.12, None),
        (1.03, 0.64, 1.882997),
        (-2.658, 0.08, None),
        (-0.921, 0.15, 1.84666),  # 10
        (1.216, 0.11, None),
        (-10.234, 0.19, 1.834807),
        (-0.994, d13, None),
        (8.57, 0.26, 1.696797),
        (-2.016, d15, None),  # 15
        (INF, 0.37, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813091B2/embodiment-4")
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
