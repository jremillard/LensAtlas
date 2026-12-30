"""Endoscope objective, 6 elements, 1 mm, f/3.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.328947

ROWS = [  # radius, thickness, index
    (5.4983, 0.3436, 1.883),  # 1
    (0.8851, 1.3387, None),
    (3.1007, 0.4124, 1.72342),
    (-6.9867, 0.2456, None),
    (6.4144, 0.2062, 1.6968),  # 5
    (2.4882, 0.2368, None),
    (INF, 0.086, None),
    (3.4511, 0.8753, 1.6583),
    (-2.8298, 0.0932, None),
    (2.213, 0.7745, 1.6968),  # 10
    (-6.8452, 0.4152, None),
    (-1.5863, 0.3436, 1.72825),
    (-5.3578, 0.8408, None),
    (INF, 0.3436, 1.51633),
    (INF, -0.105468, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4806001A/embodiment-11")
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
lens = build(ROWS, angle=70.041)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
