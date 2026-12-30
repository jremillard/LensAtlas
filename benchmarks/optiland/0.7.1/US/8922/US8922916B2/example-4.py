"""Magnifying endoscope objective, 9 elements, 1 to 1.47 mm. Optiland 0.7.1.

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
    1: (0.748, 0.125, 0.102, 0.857),
    2: (0.199, 0.675, 0.777, 0.181),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.305, 1.883),  # 1
        (0.915, 0.378, None),
        (INF, 0.203, 1.7174),
        (INF, 0.383, None),
        (INF, 0.237, 1.883),  # 5
        (0.776, 0.733, 1.4388),
        (-1.203, d7, None),
        (2.788, 0.446, 1.497),
        (-1.256, d9, None),
        (INF, d10, None),  # 10
        (INF, 0.523, 1.7552),
        (-0.6, 0.203, 1.883),
        (2.604, d13, None),
        (1.413, 0.722, 1.5182),
        (INF, 0.257, None),  # 15
        (2.778, 0.881, 1.4388),
        (-0.968, 0.271, 1.9229),
        (-2.404, 0.837, None),
        (INF, 2.169, 1.5592),
        (INF, 0.203, 1.5163),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8922916B2/example-4")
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
