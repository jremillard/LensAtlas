"""Zoom lens, 19 elements, 36 to 342.49 mm, f/3.4 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d29, d34
    1: (2.08, 37.04, 3.36, 19.32, 15.35, 41.0324),
    2: (48.12, 14.23, 14.82, 7.29, 19.24, 60.01425),
    3: (72.38, 3.24, 19.83, 1.74, 2.01, 88.44646),
}


def rows(d5, d13, d19, d22, d29, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (150.454, 3.0, 1.834),  # 1
        (76.161, 9.0, 1.497),
        (-535.0, 0.2, None),
        (73.208, 6.8, 1.497),
        (688.044, d5, None),  # 5
        (4487.277, 1.9, 1.83481),
        (29.607, 6.4, None),
        (-79.843, 1.5, 1.804),
        (92.957, 1.0, None),
        (51.272, 5.5, 1.84666),  # 10
        (-53.214, 0.8, None),
        (-50.955, 1.5, 1.804),
        (93.576, d13, None),
        (INF, 1.0, None),
        (76.26, 3.3, 1.60311),  # 15
        (-77.588, 0.2, None),
        (37.128, 5.2, 1.48749),
        (-63.248, 1.5, 1.84666),
        (260.156, d19, None),
        (-46.686, 1.5, 1.70154),  # 20
        (36.228, 3.8, 1.84666),
        (375.421, d22, None),
        (-93.888, 3.6, 1.5725),
        (-34.97, 0.2, None),
        (132.184, 3.5, 1.56384),  # 25
        (-87.468, 0.2, None),
        (47.029, 7.0, 1.497),
        (-33.76, 1.8, 1.834),
        (1534.687, d29, None),
        (319.747, 1.5, 1.804),  # 30
        (47.717, 2.0, None),
        (311.32, 1.5, 1.7725),
        (85.055, 3.0, 1.78472),
        (INF, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189557A/example-8")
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
