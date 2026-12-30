"""Endoscope objective, 10 elements, 1.06 to 2.17 mm, f/7.97 to 12.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.053  # no value depends on it

POSITIONS = {  # d9, d13, d23
    1: (0.16, 2.67, -0.0002321586),
    2: (2.44, 0.39, -0.03828865),
}


def rows(d9, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.3227, 1.883),  # 1
        (1.0532, 0.5275, None),
        (INF, 0.3848, 1.514),
        (INF, 0.7409, None),
        (-4.2301, 0.3103, 1.84666),  # 5
        (4.2301, 0.633, 1.51633),
        (-1.5714, 0.2172, None),
        (4.0253, 0.5275, 1.6968),
        (-4.0253, d9, None),
        (INF, 0.1446, None),  # 10
        (-3.054, 0.1862, 1.6968),
        (1.415, 0.4468, 1.80518),
        (2.8039, d13, None),
        (INF, 0.8502, 1.72916),
        (-3.3221, 0.1241, None),  # 15
        (3.3221, 0.8502, 1.72916),
        (INF, 0.2023, None),
        (-9.2123, 0.3103, 1.84666),
        (2.2156, 1.3033, 1.6228),
        (-13.87, 0.1179, None),  # 20
        (INF, 0.2482, 1.51633),
        (INF, 3.0647, None),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6582362B2/reference-example")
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
print(json.dumps(out))
