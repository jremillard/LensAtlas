"""Zoom lens, 5 elements, 38.446 to 67 mm, f/5.67 to 7.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (13.1242, 12.15442),
    2: (7.4559, 26.91866),
    3: (3.7993, 43.69525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.254308, -4.00824e-05, -5.17054e-07, -3.50451e-08, -6.26103e-11),
    5: (-0.028111, 2.14148e-05, 5.83767e-07, 1.04688e-07, -1.72681e-11),
    8: (1.968217, -5.71816e-06, 4.30591e-07, -8.20702e-09, 5.38013e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-18.3341, 1.4515, 1.7552),  # 1
        (-45.4862, 2.9899, None),
        (10.59608, 3.0, 1.585),
        (9.2175, 0.674, None),
        (15.1156, 3.4, 1.491),  # 5
        (-16.7952, d6, None),
        (-62.8335, 3.446, 1.491),
        (-18.47548, 3.5232, None),
        (-11.2346, 1.4, 1.62299),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5541772A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
