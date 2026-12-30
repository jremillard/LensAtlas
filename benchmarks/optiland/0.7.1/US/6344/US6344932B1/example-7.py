"""Zoom lens, 11 elements, 1 to 11.74 mm, f/1.65 to 2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.12, 3.0, 1.87, 1.19, 0.1682856),
    2: (2.35, 0.77, 1.12, 1.94, 0.1661887),
    3: (2.78, 0.34, 2.3, 0.77, 0.1399264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-1.57869, -0.0377645, -0.54659, 3.47725, -9.37223, 8.7093),
    14: (-0.584644, 0.0268981, -0.00359923, 0.00263347, -0.00073364, 0.0),
    19: (-56.2967, -0.0823978, 0.0517042, 0.0306629, -0.0768289, 0.040046),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (7.872, 0.24, 1.84666),  # 1
        (4.028, 1.24, 1.696797),
        (-35.697, 0.04, None),
        (3.098, 0.66, 1.603112),
        (7.132, d5, None),  # 5
        (8.217, 0.12, 1.882997),
        (1.051, 0.56, None),
        (-1.339, 0.28, 1.66532),
        (2.521, 0.32, 1.84666),
        (-7.693, d10, None),  # 10
        (INF, 0.19, None),
        (2.526, 0.12, 1.84666),
        (2.151, 0.78, 1.58313),
        (-3.551, 0.04, None),
        (3.414, 0.13, 1.84666),  # 15
        (2.834, d16, None),
        (2.834, 0.12, 1.84666),
        (1.464, 0.71, 1.58313),
        (-4.123, d19, None),
        (INF, 0.71, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-7")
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
