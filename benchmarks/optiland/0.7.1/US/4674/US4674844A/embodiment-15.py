"""Endoscope objective, 6 elements, 1 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.322581

ROWS = [  # radius, thickness, index
    (3.1833, 0.3782, 1.883),  # 1
    (0.8334, 1.7146, None),
    (2.43, 0.7182, 1.713),
    (-2.2325, 0.025, None),
    (INF, 0.0546, None),  # 5
    (7.1362, 0.5463, 1.51633),
    (-0.7591, 0.2185, 1.80518),
    (-1.293, 0.0672, None),
    (INF, 0.1092, 1.53172),
    (INF, 0.302, None),  # 10
    (-0.888, 0.2731, 1.72825),
    (-1.1927, 0.0546, None),
    (10.5247, 0.5295, 1.51633),
    (117.0536, 0.7564, None),
    (INF, 0.3782, 1.51633),  # 15
    (INF, -0.095431, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4674844A/embodiment-15")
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
lens = build(ROWS, angle=70.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
