"""Endoscope objective, 4 elements, 1 mm, f/3.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5574, 1.883),  # 1
    (1.4786, 0.8083, None),
    (INF, 0.5574, 1.51633),
    (INF, 0.0557, None),
    (INF, 3.229, 1.883),  # 5
    (INF, 0.0, None),
    (INF, 0.2508, None),
    (3.4826, 1.3936, 1.72916),
    (-3.4826, 0.1394, None),
    (INF, 0.432, 1.51401),  # 10
    (INF, 0.1394, None),
    (2.6785, 1.2542, 1.51633),
    (-1.6389, 0.3763, 1.92286),
    (-4.6881, 0.7878, None),
    (INF, 0.5574, 1.51633),  # 15
    (INF, 0.0139, 1.513),
    (INF, 0.5574, 1.5051),
    (INF, -0.041277, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-4")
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
