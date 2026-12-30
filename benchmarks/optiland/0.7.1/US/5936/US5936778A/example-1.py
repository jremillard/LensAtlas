"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.0499974

ROWS = [  # radius, thickness, index
    (INF, 0.4257, 1.883),  # 1
    (0.9977, 0.2271, None),
    (3.5535, 0.4257, 1.62041),
    (1.1041, 0.965, None),
    (INF, 0.0568, None),  # 5
    (INF, 1.334, 1.62041),
    (-1.3524, 0.1419, None),
    (12.6871, 1.2347, 1.62041),
    (-1.1041, 0.4967, 1.84666),
    (-2.6978, 0.45, None),  # 10
    (INF, 4.9665, 1.53996),
    (INF, -0.0003687322, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5936778A/example-1")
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
lens = build(ROWS, angle=60.275)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
