"""Endoscope objective, 6 elements, 0.5286 mm, f/2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.178581

ROWS = [  # radius, thickness, index
    (INF, 0.2372, 1.88815),  # 1
    (0.6418, 0.5346, None),
    (-3.1017, 0.4, 1.97189),
    (-1.816, 0.2059, None),
    (INF, 0.44, 1.49557),  # 5
    (INF, 0.0, None),
    (INF, 0.2007, None),
    (-11.3385, 0.6, 1.88815),
    (-1.5047, 0.1042, None),
    (2.2678, 0.7012, 1.69979),  # 10
    (-1.272, 0.3018, 1.97189),
    (-10.0055, 0.3348, None),
    (1.6494, 0.8911, 1.51825),
    (INF, 0.01, 1.515),
    (INF, 0.3898, 1.507),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11543647B2/example-2")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS, angle=66.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
