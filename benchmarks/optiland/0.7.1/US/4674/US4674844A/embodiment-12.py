"""Endoscope objective, 6 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.333333

ROWS = [  # radius, thickness, index
    (INF, 0.2678, 1.883),  # 1
    (0.9363, 0.3749, None),
    (INF, 2.6888, 1.8061),
    (INF, 0.1071, None),
    (2.3091, 0.5196, 1.64769),  # 5
    (-2.3091, 0.0536, None),
    (2.5522, 0.7231, 1.51633),
    (-1.0198, 0.2678, 1.84666),
    (-5.4772, 0.4713, None),
    (INF, 0.4178, 1.51633),  # 10
    (-1.5629, 0.0536, None),
    (INF, 0.2678, 1.53172),
    (INF, 0.2892, None),
    (-1.0311, 0.2678, 1.883),
    (-1.8843, 0.5142, None),  # 15
    (INF, 0.5356, 1.51633),
    (INF, -0.114653, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4674844A/embodiment-12")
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
