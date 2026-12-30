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
    1: (0.659, 0.129, 0.105, 1.199),
    2: (0.17, 0.618, 1.136, 0.167),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (6.341, 0.314, 1.883),  # 1
        (0.864, 0.505, None),
        (INF, 0.209, 1.699),
        (INF, 0.578, None),
        (INF, 0.244, 1.9037),  # 5
        (0.739, 0.567, 1.4388),
        (-1.547, d7, None),
        (3.341, 0.478, 1.5481),
        (-1.127, d9, None),
        (INF, d10, None),  # 10
        (INF, 0.53, 1.699),
        (-0.623, 0.209, 1.883),
        (4.895, d13, None),
        (1.699, 0.735, 1.4875),
        (INF, 0.149, None),  # 15
        (2.578, 0.924, 1.4875),
        (-1.28, 0.279, 1.9229),
        (-4.759, 0.876, None),
        (INF, 2.232, 1.5592),
        (INF, 0.209, 1.5163),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8922916B2/example-2")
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
