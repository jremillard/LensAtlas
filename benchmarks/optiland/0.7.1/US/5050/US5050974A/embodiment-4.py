"""Endoscope objective, 6 elements, 1 mm, f/4.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.200803

ROWS = [  # radius, thickness, index
    (INF, 0.2801, 1.883),  # 1
    (0.612, 0.3221, None),
    (22.2335, 0.3269, 1.76182),
    (-1.1753, 0.1947, None),
    (INF, 0.288, None),  # 5
    (-2.6427, 0.2739, 1.72916),
    (-1.0365, 0.0884, None),
    (INF, 0.8403, 1.52),
    (INF, 0.112, None),
    (2.7229, 0.7899, 1.51633),  # 10
    (-0.9884, 0.2196, 1.84666),
    (-4.9509, 0.2522, None),
    (2.4923, 0.4482, 1.883),
    (INF, 0.8403, 1.54814),
    (INF, 0.2241, 1.51633),  # 15
    (INF, -0.11356, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-4")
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
lens = build(ROWS, angle=56.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
