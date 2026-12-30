"""Endoscope objective, 6 elements, 1 mm, f/3.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.321543

ROWS = [  # radius, thickness, index
    (5.7266, 0.3579, 1.883),  # 1
    (0.8615, 1.6801, None),
    (1.7123, 0.8102, 1.713),
    (-3.5156, 0.0039, None),
    (INF, 0.0659, None),  # 5
    (2.4711, 0.6563, 1.51633),
    (-0.7133, 0.2863, 1.80518),
    (-1.2246, 0.0636, None),
    (INF, 0.1034, 1.53172),
    (INF, 0.172, None),  # 10
    (-0.962, 0.2147, 1.72825),
    (-2.5078, 0.0517, None),
    (7.1019, 0.5011, 1.51633),
    (-19.3899, 0.7158, None),
    (INF, 0.3579, 1.51633),  # 15
    (INF, -0.10974, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4806001A/embodiment-9")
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
lens = build(ROWS, angle=69.135)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
