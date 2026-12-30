"""Endoscope objective, 3 elements, 1.255 mm, f/6.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.199523

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.883),  # 1
    (1.4055, 0.9106, None),
    (INF, 0.4, 1.51633),
    (INF, 0.04, None),
    (INF, 3.3313, 1.883),  # 5
    (INF, 0.1, None),
    (INF, 0.2, None),
    (INF, 1.0527, 1.883),
    (-2.5247, 0.9208, None),
    (INF, 0.62, 1.514),  # 10
    (INF, 0.3, None),
    (5.5668, 0.9115, 1.51633),
    (INF, 1.687, None),
    (INF, 0.7, 1.51633),
    (INF, 0.7, 1.53172),  # 15
    (INF, 0.06263593, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6256155B1/embodiment-33")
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
lens = build(ROWS, angle=50.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
