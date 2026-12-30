"""Endoscope objective, 5 elements, 1 mm, f/3.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.273973

ROWS = [  # radius, thickness, index
    (INF, 0.3917, 1.883),  # 1
    (0.8657, 0.4896, None),
    (4.5973, 0.8813, 1.51633),
    (INF, 0.5876, 1.52287),
    (INF, 0.0588, None),  # 5
    (INF, 0.9947, 1.883),
    (-1.9516, 0.0588, None),
    (INF, 1.1751, 1.518),
    (INF, 0.0588, None),
    (3.029, 1.1751, 1.72916),  # 10
    (-1.4244, 0.3917, 1.84666),
    (-10.1498, 0.6724, None),
    (INF, 0.7834, 1.883),
    (INF, 0.481564, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6956703B2/embodiment-11")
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
lens = build(ROWS, angle=65.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
