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
    1: (3.7992, 10.6069, 2.213, 1.27, 12.967),
    2: (2.939, 0.4289, 7.0657, 7.47, 12.761),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (52.673, 6.5, 1.8042),  # 1
        (184.619, 0.2, None),
        (40.589, 1.6, 1.7725),
        (22.445, 7.7, None),
        (508.072, 1.5, 1.60311),  # 5
        (24.888, 10.0, None),
        (-33.592, 1.4, 1.497),
        (1310.356, d8, None),
        (-141.278, 5.0, 1.835),
        (-48.003, d10, None),  # 10
        (41.009, 8.4, 1.64769),
        (-33.196, 1.0, 1.80518),
        (-96.42, 18.4, None),
        (44.646, 5.0, 1.4565),
        (-30.308, 1.0, 1.58913),  # 15
        (-46.486, d16, None),
        (-6338.448, 2.0, 1.71736),
        (37.223, 6.4, None),
        (-18.356, 1.0, 1.7552),
        (49.754, 8.1, 1.60311),  # 20
        (-26.403, 0.2, None),
        (-197.682, 5.4, 1.7725),
        (-54.292, 0.2, None),
        (69.359, 4.4, 1.60311),
        (INF, d25, None),  # 25
        (53.314, 5.5, 1.78472),
        (8444.105, 0.8, None),
        (INF, 25.0, 1.58913),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173766B2/example-3")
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
