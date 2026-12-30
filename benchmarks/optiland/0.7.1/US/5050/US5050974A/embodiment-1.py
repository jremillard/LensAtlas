"""Endoscope objective, 7 elements, 1 mm, f/3.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.253807

ROWS = [  # radius, thickness, index
    (INF, 0.3045, 1.883),  # 1
    (0.5725, 0.2253, None),
    (2.9842, 0.3228, 1.84666),
    (-1.1924, 0.0609, None),
    (INF, 0.0609, None),  # 5
    (-1.2314, 0.1827, 1.80518),
    (1.6809, 0.6395, 1.51633),
    (-0.7893, 0.0609, None),
    (5.5341, 0.1583, 1.84666),
    (1.7381, 0.8222, 1.51633),  # 10
    (-1.7381, 0.1279, None),
    (INF, 0.9135, 1.52),
    (INF, 0.2436, None),
    (2.24, 0.7004, 1.51633),
    (19.9239, 0.3045, None),  # 15
    (INF, 1.1389, 1.54869),
    (INF, 0.2436, 1.51633),
    (INF, -0.148622, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=66.849)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
