"""Endoscope objective, 3 elements, 1.231 mm, f/6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.189385

ROWS = [  # radius, thickness, index
    (INF, 0.28, 1.883),  # 1
    (1.4218, 0.4493, None),
    (INF, 3.61, 1.883),
    (INF, 0.15, None),
    (INF, 0.1, None),  # 5
    (INF, 0.6769, 1.58913),
    (-1.4741, 0.0498, None),
    (INF, 0.4, 1.52287),
    (INF, 0.03, None),
    (INF, 0.62, 1.514),  # 10
    (INF, 0.05, None),
    (INF, 0.4838, 1.51633),
    (-4.2495, 2.101, None),
    (INF, 0.7, 1.51633),
    (INF, 0.5, 1.51633),  # 15
    (INF, 0.0687186, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6256155B1/embodiment-32")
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
