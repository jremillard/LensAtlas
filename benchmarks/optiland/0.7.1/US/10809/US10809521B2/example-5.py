"""Endoscope objective, 6 elements, 1.096 mm, f/3.036. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.361001

ROWS = [  # radius, thickness, index
    (INF, 0.45, 1.888),  # 1
    (1.262, 1.03, None),
    (-10.178, 0.89, 1.972),
    (-4.5, 0.41, None),
    (INF, 0.89, 1.496),  # 5
    (INF, 0.07, None),
    (INF, 0.32, None),
    (-4.233, 0.9, 1.888),
    (-2.29, 0.15, None),
    (4.248, 1.07, 1.7),  # 10
    (-2.7, 0.67, 1.972),
    (-195.236, 0.5, None),
    (2.838, 2.89, 1.518),
    (INF, 0.02, 1.515),
    (INF, 0.78, 1.507),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10809521B2/example-5")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS, angle=64.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
