"""Endoscope objective, 5 elements, 1 mm, f/3.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.318471

ROWS = [  # radius, thickness, index
    (3.1235, 0.3038, 1.6516),  # 1
    (0.7758, 1.5519, None),
    (1.7854, 0.3038, 1.741),
    (-10.6273, 0.0608, None),
    (INF, 0.0608, None),  # 5
    (1.5013, 0.6683, 1.62041),
    (-0.6075, 0.243, 1.80518),
    (-1.2264, 0.486, None),
    (-0.6198, 0.3038, 1.72825),
    (-1.8226, 0.419022, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4674844A/embodiment-2")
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
lens = build(ROWS, angle=57.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
