"""Endoscope objective, 6 elements, 1.071 mm, f/2.906. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.368548

ROWS = [  # radius, thickness, index
    (INF, 0.45, 1.888),  # 1
    (1.366, 1.03, None),
    (-12.038, 1.27, 1.972),
    (-4.4, 0.44, None),
    (INF, 0.89, 1.496),  # 5
    (INF, 0.07, None),
    (INF, 0.32, None),
    (-6.155, 0.9, 1.888),
    (-2.227, 0.15, None),
    (6.63, 1.2, 1.7),  # 10
    (-2.66, 0.67, 1.972),
    (-28.953, 0.5, None),
    (3.03, 2.22, 1.518),
    (INF, 0.02, 1.515),
    (INF, 0.78, 1.507),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10809521B2/example-6")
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
lens = build(ROWS, angle=63.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
