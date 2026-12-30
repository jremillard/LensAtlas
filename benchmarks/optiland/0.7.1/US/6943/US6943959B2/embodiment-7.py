"""Endoscope objective with two magnifications, embodiment 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d15, d20
    1: (1.869, 0.925, 0.02440949),
    2: (0.35, 2.445, 0.05578625),
}


def rows(d8, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.2798, 1.883),  # 1
        (1.0493, 0.5456, None),
        (INF, 2.6232, 1.8061),
        (INF, 0.3848, None),
        (-1.2304, 0.5774, 1.69895),  # 5
        (-1.3925, 0.0962, None),
        (INF, 0.5774, 1.515),
        (INF, d8, None),
        (3.3268, 0.7217, 1.755),
        (-10.9735, 0.0962, None),  # 10
        (-42.8474, 0.6736, 1.755),
        (-2.922, 0.5596, None),
        (-1.6054, 0.2798, 1.7552),
        (-4.4014, 0.1749, None),
        (INF, d15, None),  # 15
        (INF, 0.4337, 1.514),
        (INF, 1.339, None),
        (INF, 0.5596, 1.51633),
        (INF, 0.5596, 1.52),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943959B2/embodiment-7")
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
