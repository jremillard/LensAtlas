"""Endoscope objective, 7 elements, 1 mm, f/5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.196078

ROWS = [  # radius, thickness, index
    (INF, 0.2938, 1.883),  # 1
    (0.5752, 0.3779, None),
    (3.6466, 0.4113, 1.76182),
    (-0.6895, 0.1763, 1.60729),
    (-1.7504, 0.0588, None),  # 5
    (INF, 0.0588, None),
    (-4.2368, 0.2644, 1.72916),
    (-1.217, 0.0588, None),
    (INF, 0.47, 1.51633),
    (INF, 0.4113, 1.52),  # 10
    (INF, 0.0588, None),
    (10.21, 0.2627, 1.84666),
    (1.0151, 0.8813, 1.51633),
    (-2.7301, 0.2563, None),
    (2.4108, 0.47, 1.883),  # 15
    (INF, 0.9988, None),
    (INF, 0.235, 1.51633),
    (INF, -0.462124, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-5")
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
lens = build(ROWS, angle=56.79)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
