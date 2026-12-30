"""Endoscope objective, 7 elements, 1 mm, f/3.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.332226

ROWS = [  # radius, thickness, index
    (5.9912, 0.375, 1.883),  # 1
    (0.9537, 0.525, None),
    (3.7795, 0.225, 1.883),
    (2.2136, 1.1585, None),
    (2.5094, 0.4591, 1.72825),  # 5
    (-3.745, 0.1125, None),
    (INF, 0.3134, None),
    (4.7584, 0.7459, 1.58913),
    (-0.8785, 0.3, 1.80518),
    (-2.0123, 0.4069, None),  # 10
    (5.0897, 0.525, 1.6583),
    (-4.6412, 0.3298, None),
    (-1.4135, 0.225, 1.80518),
    (-3.4758, 0.0088, None),
    (INF, 0.075, 1.51633),  # 15
    (INF, 0.75, None),
    (INF, 0.375, 1.51633),
    (INF, -0.097087, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4806001A/embodiment-13")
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
lens = build(ROWS, angle=70.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
