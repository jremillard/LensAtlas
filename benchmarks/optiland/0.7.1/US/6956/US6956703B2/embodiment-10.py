"""Endoscope objective, 5 elements, 1 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.277008

ROWS = [  # radius, thickness, index
    (INF, 0.3631, 1.883),  # 1
    (0.7413, 0.3268, None),
    (2.1268, 1.18, 1.51633),
    (INF, 0.0545, None),
    (INF, 0.9077, 1.883),  # 5
    (-1.779, 0.0545, None),
    (INF, 1.0892, 1.518),
    (INF, 0.0545, None),
    (2.4284, 1.0892, 1.72916),
    (-1.3261, 0.3631, 1.84666),  # 10
    (-13.3039, 0.5319, None),
    (INF, 0.7261, 1.883),
    (INF, 0.428591, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6956703B2/embodiment-10")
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
lens = build(ROWS, angle=59.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
