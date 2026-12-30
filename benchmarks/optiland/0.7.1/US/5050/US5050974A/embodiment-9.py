"""Endoscope objective, 7 elements, 1 mm, f/4.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.219298

ROWS = [  # radius, thickness, index
    (INF, 0.3083, 1.883),  # 1
    (0.4949, 0.2401, None),
    (-3.9191, 0.4316, 1.76182),
    (-0.8797, 0.0617, None),
    (INF, 0.2279, None),  # 5
    (3.6532, 0.1233, 1.84666),
    (1.2519, 0.5584, 1.51633),
    (-0.8993, 0.0617, None),
    (INF, 0.2466, 1.51633),
    (INF, 0.4316, 1.52),  # 10
    (INF, 0.1467, None),
    (3.8777, 0.2757, 1.84666),
    (0.9114, 0.9248, 1.51633),
    (-13.0363, 0.2774, None),
    (2.5448, 0.4932, 1.883),  # 15
    (INF, 0.9248, 1.54814),
    (INF, 0.2466, 1.51633),
    (INF, -0.10427, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-9")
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
lens = build(ROWS, angle=46.82)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
