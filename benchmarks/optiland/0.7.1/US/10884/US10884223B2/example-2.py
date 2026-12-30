"""Endoscope objective, 5 elements, 0.5 mm, f/3.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.165017

ROWS = [  # radius, thickness, index
    (INF, 0.2094, 1.88815),  # 1
    (0.6637, 0.4128, None),
    (-4.2118, 0.4806, 1.97189),
    (-2.5093, 0.4327, None),
    (INF, 0.4188, 1.49557),  # 5
    (INF, 0.0, None),
    (INF, 0.1421, None),
    (6.0661, 0.6083, 1.69979),
    (-1.2925, 0.2488, None),
    (1.3596, 0.8311, 1.65425),  # 10
    (-1.017, 0.3243, 1.97189),
    (-7.1147, 0.0792, None),
    (INF, 0.4711, 1.51825),
    (INF, 0.01, 1.515),
    (INF, 0.37, 1.507),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10884223B2/example-2")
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
lens = build(ROWS, angle=65.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
