"""Converter lens, 8 elements, 12 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 4.28571

ROWS = [  # radius, thickness, index
    (73.5995, 1.6, 1.60311),  # 1
    (13.1708, 2.6, None),
    (-22.7316, 4.0, 1.60311),
    (16.954, 5.0, 1.5927),
    (-141.3424, 12.1447, None),  # 5
    (INF, 1.2, None),
    (30.9708, 2.6, 1.60311),
    (-21.4345, 1.0, None),
    (-15.4357, 1.2, 1.80518),
    (-22.5564, 18.7464, None),  # 10
    (-35.2138, 2.4, 1.60311),
    (-19.9338, 0.2, None),
    (20.6973, 5.4, 1.53172),
    (-15.2692, 1.2, 1.80518),
    (-67.7718, 20.503398, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5218475A/lens-table-2")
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
lens = build(ROWS, angle=19.35)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
