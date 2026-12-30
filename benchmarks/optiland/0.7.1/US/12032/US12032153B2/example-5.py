"""Endoscope objective, 6 elements, 1 mm, f/3.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.326797

ROWS = [  # radius, thickness, index
    (INF, 0.3816, 1.88815),  # 1
    (1.2607, 1.3172, None),
    (-8.3502, 0.8333, 1.83932),
    (-3.7874, 0.7949, None),
    (INF, 1.1423, 1.88815),  # 5
    (-3.2268, 0.0795, None),
    (INF, 0.0477, None),
    (INF, 0.6359, 1.49557),
    (INF, 0.5873, None),
    (5.4054, 1.3514, 1.88815),  # 10
    (-1.5808, 0.4769, 1.97189),
    (-8.5141, 0.5984, None),
    (5.5644, 0.9539, 1.51825),
    (INF, 0.0318, None),
    (INF, 0.7949, 1.6135),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12032153B2/example-5")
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
lens = build(ROWS, angle=80.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
