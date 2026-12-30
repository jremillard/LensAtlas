"""Endoscope objective, 6 elements, 1.056 mm, f/2.951. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.357845

ROWS = [  # radius, thickness, index
    (INF, 0.45, 1.888),  # 1
    (1.368, 1.03, None),
    (-5.818, 1.0, 1.972),
    (-3.68, 0.57, None),
    (INF, 0.89, 1.496),  # 5
    (INF, 0.07, None),
    (INF, 0.3, None),
    (119.771, 1.15, 1.888),
    (-3.155, 0.41, None),
    (4.431, 1.39, 1.7),  # 10
    (-2.32, 0.67, 1.972),
    (-51.038, 0.42, None),
    (3.1, 1.56, 1.518),
    (INF, 0.02, 1.515),
    (INF, 0.78, 1.507),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10809521B2/example-4")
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
lens = build(ROWS, angle=65.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
