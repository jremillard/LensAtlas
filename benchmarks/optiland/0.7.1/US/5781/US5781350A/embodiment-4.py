"""Endoscope objective, 5 elements, 1.68 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.3

ROWS = [  # radius, thickness, index
    (INF, 1.47, 1.883),  # 1
    (1.399, 0.07, None),
    (INF, 0.02, None),
    (INF, 1.26, 1.7725),
    (-1.141, 0.05, None),  # 5
    (8.039, 0.3, 1.80518),
    (1.682, 0.91, 1.72916),
    (-2.799, 0.05, None),
    (2.908, 0.3, 1.7552),
    (1.504, 0.82, None),  # 10
    (INF, 0.5, 1.524),
    (INF, 1.0, 1.53996),
    (INF, -0.004787, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5781350A/embodiment-4")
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
lens = build(ROWS, angle=53.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
