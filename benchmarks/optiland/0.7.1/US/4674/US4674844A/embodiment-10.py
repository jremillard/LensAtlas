"""Endoscope objective, 6 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.333333

ROWS = [  # radius, thickness, index
    (4.0027, 0.3336, 1.883),  # 1
    (0.8672, 0.5337, None),
    (INF, 0.3336, 1.53172),
    (INF, 0.2763, None),
    (3.3266, 0.3885, 1.741),  # 5
    (-5.1676, 0.2001, None),
    (-1.3143, 0.7465, 1.741),
    (-1.3763, 0.0667, None),
    (INF, 0.0667, None),
    (1.1237, 0.9237, 1.51633),  # 10
    (-0.8226, 0.2668, 1.80518),
    (-1.4219, 0.4003, None),
    (-0.8672, 0.3336, 1.72825),
    (-1.8779, 0.6671, None),
    (INF, 0.3336, 1.51633),  # 15
    (INF, -0.094458, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4674844A/embodiment-10")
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
