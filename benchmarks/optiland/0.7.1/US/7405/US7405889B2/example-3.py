"""Zoom lens, 5 elements, 5.92 to 11.5 mm, f/3.58 to 5. Optiland 0.7.1.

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
    1: (6.6, 6.57, 1.23),
    2: (3.56, 8.45, 1.22),
    3: (1.3, 11.18, 1.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.202, 0.00894481, -0.000615065, 4.52314e-05, -1.53842e-06, 0.0),
    6: (-4.132, 0.00581884, -0.000401777, 5.33499e-05, -4.5842e-06, -1e-07),
    9: (0.0, 0.00474901, -8.09534e-05, 0.000132302, -8.52519e-06, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (27.175, 1.2, 1.8061),  # 1
        (3.327, 1.6, None),
        (6.087, 1.7, 1.84666),
        (12.927, d4, None),
        (INF, -0.2, None),  # 5
        (4.355, 1.8, 1.7433),
        (50.0, 0.85, 1.84666),
        (5.063, 2.75, 1.51633),
        (-20.026, d9, None),
        (INF, 1.3, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-3")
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
