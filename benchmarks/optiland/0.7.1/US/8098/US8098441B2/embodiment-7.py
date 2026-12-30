"""Endoscope objective, 5 elements, 1 mm, f/6.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.15949

ROWS = [  # radius, thickness, index
    (13.0938, 0.4642, 1.88815),  # 1
    (0.8419, 0.722, None),
    (21.1224, 0.9523, 1.81078),
    (-7.1625, 0.1071, None),
    (INF, 0.0311, None),  # 5
    (INF, 1.7138, 1.81078),
    (-1.8911, 0.119, None),
    (4.4723, 1.2261, 1.73234),
    (-1.3127, 0.369, 1.93429),
    (-6.3088, 0.99, None),  # 10
    (INF, 1.62, 1.51825),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US8098441B2/embodiment-7")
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
lens = build(ROWS, angle=80.8907)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
