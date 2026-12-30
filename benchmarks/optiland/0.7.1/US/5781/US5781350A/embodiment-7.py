"""Endoscope objective, 5 elements, 1.75 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.3125

ROWS = [  # radius, thickness, index
    (INF, 1.5, 1.883),  # 1
    (1.331, 0.05, None),
    (INF, 0.02, None),
    (7.143, 1.31, 1.7725),
    (-1.085, 0.13, None),  # 5
    (-43.866, 0.32, 1.80518),
    (1.591, 0.59, 1.72916),
    (-6.83, 0.05, None),
    (1.651, 0.49, 1.7552),
    (1.366, 0.8, None),  # 10
    (INF, 0.5, 1.524),
    (INF, 1.0, 1.53996),
    (INF, -0.033383, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5781350A/embodiment-7")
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
lens = build(ROWS, angle=49.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
