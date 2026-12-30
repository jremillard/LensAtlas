"""Zoom lens, 9 elements, 28.84 to 101.42 mm, f/3.4 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13, d17
    1: (9.0, 1.0, 2.78, 14.06, 7.471585),
    2: (12.58, 4.96, 5.15, 4.07, 34.94536),
    3: (0.8, 6.42, 5.81, 0.75, 70.29078),
}

ASPHERES = {  # surface: K, A4, A6
    9: (4.986, -3.292e-06, 5.482e-07),
    13: (-3.21, -7.421e-05, 2.271e-07),
    14: (-0.7195, -1.991e-06, -5.659e-08),
}  # fmt: skip


def rows(d4, d7, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-65.07, 1.3, 1.48749),  # 1
        (23.64, 2.72, None),
        (26.42, 2.2, 1.69895),
        (58.53, d4, None),
        (14.74, 1.0, 1.84666),  # 5
        (12.31, 3.2, 1.48749),
        (-51.23, d7, None),
        (INF, 1.5, None),
        (-21.12, 1.5, 1.6932),
        (-29.42, 2.0, 1.84666),  # 10
        (-107.14, d11, None),
        (-262.99, 3.6, 1.7725),
        (-16.08, d13, None),
        (-20.02, 2.5, 1.84666),
        (-15.59, 0.27, None),  # 15
        (-15.13, 2.0, 1.7725),
        (375.01, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-36")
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
