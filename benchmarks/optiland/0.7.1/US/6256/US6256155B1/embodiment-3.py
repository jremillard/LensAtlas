"""Endoscope objective, 3 elements, 1.252 mm, f/4.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.258144

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.883),  # 1
    (1.5373, 0.7663, None),
    (INF, 4.888, 1.883),
    (INF, 0.15, None),
    (INF, 0.1, None),  # 5
    (9.0386, 1.1776, 1.883),
    (-3.7585, 0.05, None),
    (INF, 0.4, 1.52287),
    (INF, 0.03, None),
    (INF, 1.0, 1.514),  # 10
    (INF, 0.2, None),
    (-14.271, 0.4844, 1.83481),
    (-4.611, 2.6442, None),
    (INF, 0.5, 1.51633),
    (INF, 0.5, 1.51633),  # 15
    (INF, 0.056129, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6256155B1/embodiment-3")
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
lens = build(ROWS, angle=49.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
