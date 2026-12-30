"""Zoom lens, 5 elements, 5.904 to 11.498 mm, f/3.58 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (6.46, 7.51, 1.2),
    2: (3.68, 9.43, 1.19),
    3: (1.3, 12.66, 1.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.497, -0.000519094, -8.99866e-05, 3.08269e-06, -4.03659e-10),
    6: (-1.345, 0.00168161, 7.65859e-05, -9.37869e-06, 8.94817e-07),
    9: (0.0, 0.00357902, 0.000392389, 2.36601e-06, 2.89859e-08),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (114.165, 1.0, 1.8061),  # 1
        (3.318, 1.4, None),
        (6.53, 1.7, 1.84666),
        (20.319, d4, None),
        (INF, -0.2, None),  # 5
        (4.04, 2.3, 1.58313),
        (-927.117, 0.8, 1.84666),
        (7.532, 2.4, 1.48749),
        (-11.782, d9, None),
        (INF, 1.3, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-5")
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
