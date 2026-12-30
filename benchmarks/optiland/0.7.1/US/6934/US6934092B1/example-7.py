"""Zoom lens, 7 elements, 1 to 2.97 mm, f/2.85 to 5.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d9, d15, d17
    1: (2.7, 1.99, 0.53, 1.098881),
    2: (0.48, 0.57, 1.86, 1.090709),
    3: (0.42, 0.28, 2.24, 1.087824),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.145983, -0.0679192, -0.0253234, -0.00273981, -0.000331441),
}  # fmt: skip


def rows(d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (77.194, 0.4, 1.84666),  # 1
        (-12.262, 0.08, None),
        (10.325, 0.27, 1.772499),
        (1.805, 0.31, None),
        (3.038, 0.21, 1.693501),  # 5
        (1.325, 0.46, None),
        (1.517, 0.4, 1.698947),
        (2.208, d8, None),
        (INF, d9, None),
        (1.334, 0.64, 1.583126),  # 10
        (-4.412, 0.08, None),
        (8.019, 0.32, 1.84666),
        (1.314, 0.14, None),
        (4.223, 0.4, 1.834),
        (-4.136, d15, None),  # 15
        (INF, 0.82, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6934092B1/example-7")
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
