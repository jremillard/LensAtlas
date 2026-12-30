"""Zoom lens, 5 elements, 5.9 to 11.5 mm, f/3.62 to 5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9
    1: (7.29, 6.56),
    2: (3.84, 8.37),
    3: (1.3, 10.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.269, 0.00623206, -0.000363433, 2.22372e-05, -6.6219e-07),
    6: (-3.18, 0.00424973, -0.000198823, 3.04193e-05, -2.69865e-06),
    9: (0.0, 0.00493949, -0.00013415, 0.000174837, -1.48151e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (73.835, 1.2, 1.8061),  # 1
        (3.773, 1.6, None),
        (6.842, 1.7, 1.84666),
        (17.434, d4, None),
        (INF, -0.2, None),  # 5
        (4.407, 1.8, 1.7433),
        (-200.0, 0.8, 1.80518),
        (5.242, 2.76, 1.48749),
        (-26.974, d9, None),
        (INF, 1.3, 1.51633),  # 10
        (INF, 1.18, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-1")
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
