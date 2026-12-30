"""Endoscope objective, 6 elements, 0.5262 mm, f/2.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.177172

ROWS = [  # radius, thickness, index
    (INF, 0.2227, 1.88815),  # 1
    (0.6837, 0.5233, None),
    (-3.1793, 0.4788, 1.97189),
    (-1.8898, 0.2673, None),
    (INF, 0.4454, 1.49557),  # 5
    (INF, 0.0, None),
    (INF, 0.2116, None),
    (-7.9376, 0.5902, 1.88815),
    (-1.4053, 0.0891, None),
    (2.1058, 0.7016, 1.69979),  # 10
    (-1.3563, 0.3007, 1.97189),
    (INF, 0.2906, None),
    (1.6281, 0.8352, 1.51825),
    (INF, 0.01, 1.515),
    (INF, 0.3898, 1.507),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11543647B2/example-1")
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
lens = build(ROWS, angle=66.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
