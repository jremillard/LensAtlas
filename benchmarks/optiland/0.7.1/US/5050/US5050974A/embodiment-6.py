"""Endoscope objective, 7 elements, 1 mm, f/5.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.185529

ROWS = [  # radius, thickness, index
    (INF, 0.2501, 1.883),  # 1
    (0.7277, 0.2339, None),
    (4.3359, 0.4153, 1.84666),
    (-1.4744, 0.1366, None),
    (INF, 0.0362, None),  # 5
    (-0.9343, 0.3474, 1.51633),
    (-0.4485, 0.2293, 1.84666),
    (-0.7496, 0.0556, None),
    (9.6712, 0.4725, 1.6583),
    (-1.5915, 0.0556, None),  # 10
    (INF, 0.3891, 1.52),
    (INF, 0.3335, 1.51633),
    (INF, 0.4169, None),
    (-1.007, 0.2628, 1.84666),
    (-1.3897, 0.2501, None),  # 15
    (2.4619, 0.4558, 1.7725),
    (INF, 0.8338, 1.54814),
    (INF, 0.2223, 1.51633),
    (INF, -0.143846, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-6")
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
lens = build(ROWS, angle=57.095)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
