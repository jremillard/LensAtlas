"""Endoscope objective, 6 elements, 1 mm, f/3.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.332226

ROWS = [  # radius, thickness, index
    (5.7307, 0.3582, 1.883),  # 1
    (0.9213, 1.514, None),
    (3.4686, 0.451, 1.72342),
    (-2.7135, 0.4225, None),
    (INF, 0.0335, None),  # 5
    (-1.9941, 0.2149, 1.64769),
    (10.3571, 0.5806, 1.7859),
    (-2.3442, 0.0116, None),
    (2.4393, 0.7777, 1.6968),
    (-4.4832, 0.4755, None),  # 10
    (-1.1857, 0.3582, 1.72825),
    (-1.8661, 0.9316, None),
    (INF, 0.3582, 1.51633),
    (INF, -0.098504, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4806001A/embodiment-8")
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
lens = build(ROWS, angle=70.015)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
