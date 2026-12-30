"""Endoscope objective, 6 elements, 0.5373 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.19121

ROWS = [  # radius, thickness, index
    (INF, 0.2326, 1.88815),  # 1
    (0.6675, 0.4938, None),
    (-12.6752, 0.4994, 1.97189),
    (-2.6882, 0.1172, None),
    (INF, 0.4454, 1.49557),  # 5
    (INF, 0.0, None),
    (INF, 0.198, None),
    (-4.2927, 0.5991, 1.88815),
    (-1.3857, 0.0921, None),
    (2.1456, 0.6994, 1.69979),  # 10
    (-1.4128, 0.3001, 1.97189),
    (-19.0871, 0.2027, None),
    (1.3844, 1.0779, 1.51825),
    (INF, 0.01, 1.515),
    (INF, 0.3898, 1.507),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11543647B2/example-3")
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
lens = build(ROWS, angle=66.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
