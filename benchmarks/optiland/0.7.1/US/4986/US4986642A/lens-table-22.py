"""Endoscope objective, 7 elements, 1 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.1839, 1.883),  # 1
    (0.7822, 1.1873, None),
    (11.7683, 0.3704, 1.7859),
    (1.275, 0.9194, 1.64769),
    (-1.611, 0.0, None),  # 5
    (INF, 0.2443, None),
    (INF, 0.1313, 1.51633),
    (INF, 0.3152, None),
    (4.0305, 0.3677, 1.53256),
    (-0.943, 0.1313, 1.84666),  # 10
    (-1.5808, 0.0263, None),
    (1.8529, 0.415, 1.72916),
    (-1.8529, 0.1313, 1.72825),
    (1.2774, 0.3888, None),
    (INF, 0.6751, 1.54869),  # 15
    (INF, 0.394, 1.51633),
    (INF, 2.0273, 1.695),
    (INF, 0.0005, None),
    (INF, 0.2842, 1.695),
    (INF, 0.0004, None),  # 20
    (INF, 0.1313, 1.51633),
    (INF, -0.177323, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/lens-table-22")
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
