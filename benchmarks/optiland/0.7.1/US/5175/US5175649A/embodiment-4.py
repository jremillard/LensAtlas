"""Zoom lens, 6 elements, 10 to 20 mm, f/4 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (16.492, 4.894, 1.16613),
    2: (7.639, 7.71, 1.145939),
    3: (1.0, 11.932, 1.094429),
}


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (4331.5204, 1.0, 1.7725),  # 1
        (9.6465, 3.0243, None),
        (12.1915, 1.9, 1.80518),
        (20.0784, d4, None),
        (INF, 0.2, None),  # 5
        (23.7852, 1.9, 1.757),
        (-21.9595, 0.2, None),
        (7.9079, 3.4046, 1.57309),
        (-15.6754, 3.6339, 1.80518),
        (5.7775, 5.6536, None),  # 10
        (19.7842, 1.9, 1.7725),
        (-41.9424, d12, None),
        (INF, 0.6, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175649A/embodiment-4")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
