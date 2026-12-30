"""Endoscope objective, 5 elements, 1.67 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.298214

ROWS = [  # radius, thickness, index
    (INF, 1.89, 1.883),  # 1
    (1.141, 0.06, None),
    (INF, 0.02, None),
    (6.587, 1.28, 1.7352),
    (-1.092, 0.05, None),  # 5
    (7.305, 0.3, 1.80518),
    (1.384, 0.95, 1.741),
    (-3.099, 0.05, None),
    (2.715, 0.3, 1.74077),
    (1.478, 0.82, None),  # 10
    (INF, 0.5, 1.524),
    (INF, 1.0, 1.53996),
    (INF, -7.1e-05, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5781350A/embodiment-2")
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
lens = build(ROWS, angle=54.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
