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
    (95.65, 19.43, 1.43387),  # 1
    (-741.73, 1.23, None),
    (96.99, 19.13, 1.497),
    (-271.67, 0.05, None),
    (-271.28, 5.63, 1.7725),  # 5
    (251.37, 0.51, None),
    (63.25, 6.14, 1.56873),
    (50.52, 26.68, None),
    (-9263.01, 6.14, 1.80518),
    (-154.19, 2.56, 1.56873),  # 10
    (132.0, 47.14, None),
    (-139.34, 5.11, 1.497),
    (-56.66, 1.84, 1.874),
    (111.76, 5.11, 1.497),
    (-211.44, 1.82, None),  # 15
    (INF, 1.23, 1.51633),
    (INF, 1.53, 1.40586),
    (INF, 1.23, 1.51633),
    (INF, 3.27, None),
    (229.36, 4.3, 1.497),  # 20
    (-96.85, 4.64, None),
    (-49.51, 1.53, 1.69895),
    (71.51, 4.6, 1.7725),
    (251.81, 21.36, None),
    (-411.68, 6.14, 1.801),  # 25
    (-64.93, 0.1, None),
    (192.44, 4.09, 1.85026),
    (-24062.97, 123.427208, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5140462A/example-2")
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
