"""Endoscope objective, 5 elements, 1 mm, f/3.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.27248

ROWS = [  # radius, thickness, index
    (INF, 0.3507, 1.883),  # 1
    (0.8101, 0.5436, None),
    (1.9831, 0.8767, 1.514),
    (INF, 0.0526, None),
    (INF, 1.4027, 1.883),  # 5
    (-2.062, 0.2104, None),
    (3.0106, 1.4027, 1.755),
    (-1.2975, 0.4384, 1.92286),
    (-6.8418, 0.5786, None),
    (INF, 0.7014, 1.51633),  # 10
    (INF, 0.403135, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6956703B2/embodiment-1")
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
lens = build(ROWS, angle=54.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
