"""Endoscope objective, 3 elements, 1.103 mm, f/4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.222828

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.883),  # 1
    (1.3595, 0.543, None),
    (INF, 4.688, 1.883),
    (INF, 0.15, None),
    (INF, 0.2, None),  # 5
    (-12.1267, 0.4947, 1.883),
    (-2.618, 0.1735, None),
    (INF, 0.4, 1.52287),
    (INF, 0.1, None),
    (-12.2163, 0.5211, 1.883),  # 10
    (-3.3203, 0.15, None),
    (INF, 0.62, 1.514),
    (INF, 0.03, None),
    (INF, 0.4, 1.52287),
    (INF, 2.0182, None),  # 15
    (INF, 0.7, 1.51633),
    (INF, 0.5, 1.51633),
    (INF, 0.0554089, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6256155B1/embodiment-1")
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
lens = build(ROWS, angle=59.85)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
