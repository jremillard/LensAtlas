"""Endoscope objective, 7 elements, 1 mm, f/4.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.207469

ROWS = [  # radius, thickness, index
    (INF, 0.2987, 1.883),  # 1
    (0.492, 0.221, None),
    (30.2837, 0.2747, 1.84666),
    (-1.1561, 0.0597, None),
    (INF, 0.1016, None),  # 5
    (-4.1194, 0.1792, 1.80518),
    (2.147, 0.4779, 1.51633),
    (-0.7172, 0.1135, None),
    (-46.569, 0.1553, 1.84666),
    (1.264, 0.7168, 1.51633),  # 10
    (-1.7141, 0.1254, None),
    (INF, 0.2389, 1.51633),
    (INF, 0.4182, 1.52),
    (INF, 0.2389, 1.51633),
    (INF, 0.0896, None),  # 15
    (2.3145, 0.7168, 1.53172),
    (-8.4075, 0.6094, None),
    (INF, 1.1171, 1.54869),
    (INF, 0.2389, 1.51633),
    (INF, -0.157817, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-2")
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
lens = build(ROWS, angle=66.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
