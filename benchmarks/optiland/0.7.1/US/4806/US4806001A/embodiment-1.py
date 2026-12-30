"""Endoscope objective, 6 elements, 1 mm, f/3.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.331126

ROWS = [  # radius, thickness, index
    (4.4097, 0.2877, 1.883),  # 1
    (0.7457, 1.0472, None),
    (2.0242, 0.3049, 1.741),
    (INF, 0.351, None),
    (INF, 0.3049, 1.741),  # 5
    (-2.0242, 0.0575, None),
    (INF, 0.0575, None),
    (1.6116, 0.5696, 1.51633),
    (-1.0213, 0.2301, 1.80518),
    (-2.1617, 0.0575, None),  # 10
    (INF, 0.2877, 1.53172),
    (INF, 0.3625, None),
    (-0.8009, 0.2301, 1.72825),
    (-1.3705, 0.3855, None),
    (INF, 0.5754, 1.51633),  # 15
    (INF, -0.143599, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4806001A/embodiment-1")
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
lens = build(ROWS, angle=50.463)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
