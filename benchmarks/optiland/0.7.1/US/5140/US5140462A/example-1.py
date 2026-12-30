"""Telephoto lens, 14 elements, 300 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (96.18, 19.43, 1.43387),  # 1
    (-711.77, 1.23, None),
    (98.44, 19.13, 1.497),
    (-272.22, 0.06, None),
    (-271.04, 5.63, 1.7725),  # 5
    (252.88, 0.51, None),
    (64.31, 6.14, 1.56873),
    (51.74, 21.42, None),
    (2696.29, 6.14, 1.80518),
    (-184.77, 2.56, 1.56873),  # 10
    (152.12, 50.52, None),
    (-161.23, 5.11, 1.497),
    (-60.17, 1.84, 1.874),
    (91.38, 5.11, 1.497),
    (-403.38, 1.82, None),  # 15
    (INF, 1.23, 1.51633),
    (INF, 1.53, 1.40586),
    (INF, 1.23, 1.51633),
    (INF, 3.27, None),
    (316.69, 4.3, 1.497),  # 20
    (-87.99, 1.7, None),
    (-49.39, 1.53, 1.69895),
    (71.98, 4.6, 1.7725),
    (257.34, 21.49, None),
    (-542.73, 6.14, 1.801),  # 25
    (-66.92, 0.1, None),
    (189.71, 4.09, 1.85026),
    (7990.34, 125.83696, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5140462A/example-1")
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
