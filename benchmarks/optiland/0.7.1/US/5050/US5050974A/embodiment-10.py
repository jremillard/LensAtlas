"""Endoscope objective, 8 elements, 1 mm, f/4.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.204918

ROWS = [  # radius, thickness, index
    (INF, 0.2488, 1.883),  # 1
    (0.7435, 0.5417, None),
    (1.3809, 0.2764, 1.84666),
    (-1.3809, 0.0276, None),
    (INF, 0.0829, None),  # 5
    (-0.8646, 0.1382, 1.84666),
    (0.8646, 0.4809, 1.51633),
    (-0.8646, 0.0553, None),
    (47.8043, 0.4146, 1.6968),
    (-1.2394, 0.0553, None),  # 10
    (INF, 0.8292, 1.52),
    (INF, 0.2266, None),
    (-1.5777, 0.1658, 1.84666),
    (-5.2858, 0.3206, 1.51633),
    (-2.7855, 0.2545, None),  # 15
    (2.3306, 0.4699, 1.7725),
    (INF, 0.8292, 1.54814),
    (INF, 0.2211, 1.51633),
    (INF, -0.123074, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-10")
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
lens = build(ROWS, angle=57.535)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
