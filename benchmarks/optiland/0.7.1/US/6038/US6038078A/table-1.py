"""Projection lens, 10 elements, 1 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.9966, 0.0359, 1.5799),  # 1
    (0.4234, 0.1009, 1.497),
    (3.3677, 0.0017, None),
    (0.4576, 0.0778, 1.7432),
    (1.9944, 0.1582, None),  # 5
    (2.4751, 0.0221, 1.49),
    (0.259, 0.1514, None),
    (0.3616, 0.0364, 1.7429),
    (1.305, 0.0378, None),
    (3.9804, 0.0193, 1.7982),  # 10
    (0.335, 0.1448, None),
    (-0.2572, 0.0249, 1.6727),
    (0.7018, 0.1091, 1.6204),
    (-0.4165, 0.0287, None),
    (3.46, 0.1005, 1.676),  # 15
    (-0.5309, 0.0017, None),
    (0.823, 0.0622, 1.7245),
    (8.7736, 0.2399, None),
    (INF, 0.3317, 1.5163),
    (INF, 0.000307, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038078A/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
