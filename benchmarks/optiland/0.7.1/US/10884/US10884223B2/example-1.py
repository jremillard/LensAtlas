"""Endoscope objective, 5 elements, 0.5 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.169492

ROWS = [  # radius, thickness, index
    (INF, 0.2115, 1.88815),  # 1
    (0.6603, 0.4242, None),
    (-3.0889, 0.4871, 1.97189),
    (-1.9529, 0.3281, None),
    (INF, 0.423, 1.49557),  # 5
    (INF, 0.0, None),
    (INF, 0.1872, None),
    (INF, 0.6251, 1.69979),
    (-1.1895, 0.2131, None),
    (1.4519, 0.8357, 1.65425),  # 10
    (-1.0589, 0.3277, 1.97189),
    (-4.3264, 0.1405, None),
    (INF, 0.4759, 1.51825),
    (INF, 0.01, 1.515),
    (INF, 0.37, 1.507),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10884223B2/example-1")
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
