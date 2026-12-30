"""Projection zoom lens, 24 to 31 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d16, d25, d30
    1: (3.6311, 10.3766, 2.213, 1.27, 12.976),
    2: (2.939, 0.4289, 6.9597, 7.1686, 12.759),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (53.027, 6.5, 1.8042),  # 1
        (170.578, 0.2, None),
        (35.507, 1.6, 1.7725),
        (21.692, 7.7, None),
        (194.307, 1.5, 1.60311),  # 5
        (23.33, 10.0, None),
        (-35.82, 1.4, 1.497),
        (217.216, d8, None),
        (-251.787, 5.0, 1.835),
        (-58.311, d10, None),  # 10
        (44.852, 8.4, 1.64769),
        (-29.194, 1.0, 1.80518),
        (-70.886, 18.4, None),
        (53.791, 5.0, 1.4565),
        (-25.128, 1.0, 1.58913),  # 15
        (-37.26, d16, None),
        (-243.849, 2.0, 1.71736),
        (41.248, 5.6, None),
        (-17.697, 1.0, 1.72825),
        (55.275, 8.1, 1.60311),  # 20
        (-25.423, 0.2, None),
        (-122.934, 5.4, 1.7725),
        (-48.627, 0.2, None),
        (69.94, 4.4, 1.60311),
        (INF, d25, None),  # 25
        (45.405, 5.5, 1.76182),
        (263.291, 0.8, None),
        (INF, 25.0, 1.58913),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173766B2/example-6")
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
print(json.dumps(out))
