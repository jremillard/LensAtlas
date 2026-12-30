"""Zoom lens, 4 elements, 3.3 to 9.9 mm, f/2.69 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (15.788, 1.5, 2.358497),
    2: (6.277, 3.295, 2.359009),
    3: (0.8, 6.397, 2.358926),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00045841, -3.4353e-06, 0.0, 0.0),
    3: (0.0, -0.00079613, 6.6261e-06, 5.273e-07, 3.5286e-08),
    4: (0.0, -0.0010761, -4.3454e-06, 0.0, 0.0),
    6: (0.0, -0.00045612, 0.00015775, -4.6602e-05, 5.0987e-06),
    8: (0.0, 0.00233, 1.2776e-05, 5.4254e-05, -4.5904e-06),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (28.624, 1.5, 1.7725),  # 1
        (4.132, 2.32, None),
        (9.489, 1.0, 1.84666),
        (18.045, d4, None),
        (INF, 0.2, None),  # 5
        (4.63, 4.63, 1.67003),
        (-3.855, 2.52, 1.84666),
        (-21.229, d8, None),
        (INF, 2.85, 1.54426),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-15")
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
