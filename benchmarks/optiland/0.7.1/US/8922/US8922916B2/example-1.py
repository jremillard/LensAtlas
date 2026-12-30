"""Magnifying endoscope objective, 9 elements, 1 to 1.52 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d9, d10, d13
    1: (0.698, 0.129, 0.105, 1.057),
    2: (0.208, 0.619, 1.002, 0.16),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (6.954, 0.314, 1.883),  # 1
        (0.873, 0.483, None),
        (INF, 0.21, 1.699),
        (INF, 0.402, None),
        (INF, 0.244, 1.883),  # 5
        (0.714, 0.705, 1.4388),
        (-1.328, d7, None),
        (2.835, 0.44, 1.4875),
        (-1.16, d9, None),
        (INF, d10, None),  # 10
        (INF, 0.489, 1.7283),
        (-0.666, 0.21, 1.883),
        (3.004, d13, None),
        (1.557, 0.747, 1.5317),
        (INF, 0.119, None),  # 15
        (2.582, 1.034, 1.4388),
        (-1.074, 0.279, 1.9229),
        (-2.909, 0.861, None),
        (INF, 2.235, 1.5592),
        (INF, 0.21, 1.5163),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8922916B2/example-1")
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
