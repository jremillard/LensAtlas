"""Endoscope objective, 5 elements, 1 mm, f/12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.1307, 1.883),  # 1
    (0.5594, 0.2802, None),
    (INF, 0.8872, 1.883),
    (INF, 0.0934, None),
    (10.8137, 0.4179, 1.60342),  # 5
    (-1.0834, 0.1167, None),
    (INF, 0.7495, 1.51633),
    (INF, 0.1167, None),
    (1.5069, 0.5487, 1.51633),
    (-0.9059, 0.2335, None),  # 10
    (-0.6953, 0.1494, 1.84666),
    (INF, 0.1868, 1.883),
    (-1.7787, 0.1167, None),
    (INF, 0.8172, 1.54869),
    (INF, 1.802, 1.68893),  # 15
    (INF, 0.0005, None),
    (INF, 0.2526, 1.68893),
    (INF, 0.0004, None),
    (INF, 0.1167, 1.51633),
    (INF, -0.1841236, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-6")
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
