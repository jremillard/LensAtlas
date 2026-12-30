"""Endoscope objective, 3 elements, 1.247 mm, f/5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.243555

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.883),  # 1
    (1.6531, 0.7157, None),
    (INF, 4.688, 1.883),
    (INF, 0.15, None),
    (INF, 0.2, None),  # 5
    (-13.2955, 0.6361, 1.883),
    (-2.3467, 0.3879, None),
    (INF, 0.4, 1.52287),
    (INF, 0.03, None),
    (INF, 0.62, 1.514),  # 10
    (INF, 0.05, None),
    (4.7058, 0.4811, 1.883),
    (14.2899, 0.1, None),
    (INF, 0.4, 1.52287),
    (INF, 1.9094, None),  # 15
    (INF, 0.7, 1.51633),
    (INF, 0.5, 1.51633),
    (INF, 0.046876, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6256155B1/embodiment-21")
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
lens = build(ROWS, angle=50.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
