"""Endoscope objective, 3 elements, 1 mm, f/3.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.258398

ROWS = [  # radius, thickness, index
    (INF, 0.295, 1.7682),  # 1
    (INF, 0.1032, None),
    (-1.7041, 0.4235, 1.883),
    (INF, 0.0442, None),
    (INF, 0.6362, 1.72916),  # 5
    (-1.1005, 0.0737, None),
    (1.8071, 0.4135, 1.883),
    (INF, 0.0442, None),
    (INF, 0.5899, 1.514),
    (INF, 0.0442, None),  # 10
    (INF, 1.0324, 1.51633),
    (INF, 0.000111, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6134056A/embodiment-19")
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
lens = build(ROWS, angle=56.65)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
