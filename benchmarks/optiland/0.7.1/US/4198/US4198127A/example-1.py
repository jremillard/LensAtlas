"""Zoom lens, 11 elements, 70 to 136 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16, d22
    1: (61.12, 5.75, 76.805465),
    2: (24.05, 3.3, 101.018635),
    3: (1.1, 1.01, 129.470873),
}


def rows(d8, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (150.649, 8.0, 1.72916),  # 1
        (-735.3, 0.2, None),
        (-5269.61, 3.0, 1.834),
        (44.106, 13.29, None),
        (-203.686, 2.8, 1.60311),  # 5
        (178.82, 5.36, None),
        (83.982, 6.5, 1.80518),
        (833.236, d8, None),
        (97.607, 6.2, 1.7725),
        (-208.329, 0.2, None),  # 10
        (51.744, 8.43, 1.713),
        (128.585, 7.0, None),
        (-173.199, 12.0, 1.80518),
        (44.022, 5.12, None),
        (132.122, 8.46, 1.67),  # 15
        (-75.081, d16, None),
        (-3077.663, 4.0, 1.57845),
        (-70.825, 0.2, None),
        (-98.25, 2.0, 1.816),
        (65.844, 1.2, None),  # 20
        (94.611, 4.5, 1.804),
        (-302.17, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4198127A/example-1")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
