"""Zoom lens, 11 elements, 1 to 2.91 mm, f/2.5 to 2.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d22, d24
    1: (0.19, 2.68, 0.77, 0.43, 0.595963),
    2: (1.22, 1.65, 0.62, 0.58, 0.597273),
    3: (2.34, 0.53, 0.44, 0.76, 0.597287),
}


def rows(d5, d11, d14, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (8.953, 0.24, 1.84666),  # 1
        (5.578, 0.78, 1.603112),
        (-104.382, 0.04, None),
        (4.326, 0.48, 1.696797),
        (9.404, d5, None),  # 5
        (5.786, 0.15, 1.804),
        (1.573, 0.47, None),
        (-16.219, 0.13, 1.772499),
        (1.399, 0.2, None),
        (1.698, 0.39, 1.84666),  # 10
        (4.827, d11, None),
        (INF, 0.26, None),
        (81.118, 0.19, 1.743198),
        (-4.514, d14, None),
        (1.345, 0.47, 1.804),  # 15
        (-366.584, 0.07, None),
        (-3.524, 0.14, 1.84666),
        (1.39, 0.34, None),
        (-4.888, 0.3, 1.696797),
        (-1.76, 0.04, None),  # 20
        (2.765, 0.47, 1.772499),
        (-10.891, d22, None),
        (INF, 0.93, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104547A/example-1")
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
