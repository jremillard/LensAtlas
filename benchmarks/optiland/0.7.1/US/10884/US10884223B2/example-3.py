"""Endoscope objective, 5 elements, 0.5 mm, f/2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.168919

ROWS = [  # radius, thickness, index
    (INF, 0.2123, 1.88815),  # 1
    (0.6781, 0.4428, None),
    (-2.5569, 0.4268, 1.97189),
    (-1.8848, 0.3455, None),
    (INF, 0.4245, 1.49557),  # 5
    (INF, 0.0, None),
    (INF, 0.1601, None),
    (6.8568, 0.7548, 1.69979),
    (-1.2464, 0.2227, None),
    (1.5085, 0.8224, 1.65425),  # 10
    (-1.0645, 0.3251, 1.97189),
    (-5.2432, 0.0933, None),
    (INF, 0.4776, 1.51825),
    (INF, 0.01, 1.515),
    (INF, 0.37, 1.507),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10884223B2/example-3")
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
lens = build(ROWS, angle=66.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
