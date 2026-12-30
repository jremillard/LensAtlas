"""Endoscope objective, 5 elements, 1 mm, f/3.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.28169

ROWS = [  # radius, thickness, index
    (INF, 0.3941, 1.883),  # 1
    (0.871, 0.6897, None),
    (2.0099, 1.1823, 1.51633),
    (INF, 0.0591, None),
    (INF, 1.1429, 1.883),  # 5
    (-2.4681, 0.2168, None),
    (4.2177, 1.3794, 1.755),
    (-1.4582, 0.4335, 1.92286),
    (-3.6015, 0.8553, None),
    (INF, 0.7882, 1.883),  # 10
    (INF, 0.457898, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6956703B2/embodiment-3")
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
lens = build(ROWS, angle=65.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
