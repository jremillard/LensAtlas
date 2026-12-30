"""Telephoto lens, 8 elements, 293.27 mm, f/2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 6.0, 1.51633),  # 1
    (INF, 1.0, None),
    (131.303, 15.5, 1.43387),
    (-472.659, 0.69, None),
    (109.103, 18.23, 1.497),  # 5
    (-450.65, 3.45, None),
    (-345.086, 5.55, 1.72047),
    (274.876, 31.3, None),
    (47.161, 6.1, 1.58913),
    (41.324, 17.08, None),  # 10
    (-214.529, 6.0, 1.80518),
    (-72.608, 2.5, 1.6134),
    (84.898, 33.2, None),
    (172.436, 2.5, 1.6968),
    (55.38, 8.0, 1.618),  # 15
    (-280.316, 3.0, None),
    (INF, 33.5, None),
    (INF, 2.0, 1.51633),
    (INF, 77.409293, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124981A/master-lens")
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
