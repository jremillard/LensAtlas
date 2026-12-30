"""Endoscope objective, 7 elements, 1 mm, f/5.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.177936

ROWS = [  # radius, thickness, index
    (INF, 0.2405, 1.883),  # 1
    (0.9296, 0.3367, None),
    (INF, 2.4146, 1.8061),
    (INF, 0.0962, None),
    (2.3932, 0.4666, 1.78472),  # 5
    (-3.2917, 0.0481, None),
    (2.3396, 0.6494, 1.51633),
    (-0.832, 0.2405, 1.84666),
    (-14.5825, 0.0962, None),
    (INF, 0.3752, 1.51633),  # 10
    (-1.4667, 0.0962, None),
    (INF, 0.7215, 1.51633),
    (INF, 0.2453, None),
    (-1.0861, 0.3848, 1.883),
    (-1.9685, 0.1717, None),  # 15
    (1.6004, 0.5435, 1.51633),
    (INF, 0.8995, 1.54869),
    (INF, 0.1924, 1.51633),
    (INF, -0.168201, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-12")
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
lens = build(ROWS, angle=50.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
