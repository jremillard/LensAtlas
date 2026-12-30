"""Endoscope objective, 6 elements, 1 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.322581

ROWS = [  # radius, thickness, index
    (3.6033, 0.2864, 1.883),  # 1
    (0.7446, 1.0439, None),
    (1.9155, 0.3136, 1.741),
    (13.9967, 0.3855, None),
    (-13.9967, 0.3136, 1.741),  # 5
    (-1.9155, 0.0573, None),
    (INF, 0.0573, None),
    (1.3927, 0.6192, 1.51633),
    (-0.9683, 0.2291, 1.80518),
    (-1.9872, 0.0573, None),  # 10
    (INF, 0.2864, 1.53172),
    (INF, 0.3023, None),
    (-0.8271, 0.2291, 1.72825),
    (-1.4614, 0.5727, None),
    (INF, 0.2864, 1.51633),  # 15
    (INF, -0.112335, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4806001A/embodiment-2")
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
lens = build(ROWS, angle=50.015)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
