"""Endoscope objective, 6 elements, 1 mm, f/5.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.182815

ROWS = [  # radius, thickness, index
    (INF, 0.2511, 1.883),  # 1
    (1.0415, 0.3516, None),
    (INF, 2.5213, 1.8061),
    (INF, 0.1005, None),
    (3.2269, 0.2511, 1.51454),  # 5
    (-1.9257, 0.0506, None),
    (2.8064, 0.3415, 1.51633),
    (-2.7808, 0.1005, None),
    (INF, 0.7534, 1.51633),
    (INF, 0.2562, None),  # 10
    (-3.4521, 0.2511, 1.84666),
    (1.0907, 0.6529, 1.51633),
    (-2.0553, 0.3813, None),
    (1.6451, 0.5676, 1.51633),
    (INF, 0.7534, 1.54869),  # 15
    (INF, 0.2009, 1.51633),
    (INF, -0.161077, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-13")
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
lens = build(ROWS, angle=28.51)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
