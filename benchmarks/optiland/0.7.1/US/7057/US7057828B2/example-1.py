"""Zoom lens, 12 elements, 1 to 15.81 mm, f/1.87 to 3.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d24
    1: (0.12, 4.34, 1.84, 0.6, 0.7962549),
    2: (3.6, 0.86, 0.69, 1.75, 0.7993336),
    3: (4.26, 0.2, 2.24, 0.2, 0.8039784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (-3.46987, 0.00452418, -0.00116451, 0.00419744, -0.00548293, 0.00210828),
}  # fmt: skip


def rows(d5, d13, d19, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (10.15, 0.28, 1.84666),  # 1
        (4.857, 1.16, 1.696797),
        (112.565, 0.04, None),
        (4.836, 0.65, 1.772499),
        (12.649, d5, None),  # 5
        (7.425, 0.14, 1.882997),
        (1.25, 0.72, None),
        (-4.043, 0.14, 1.882997),
        (17.697, 0.06, None),
        (2.258, 0.7, 1.84666),  # 10
        (-4.055, 0.05, None),
        (-2.965, 0.14, 1.785896),
        (3.65, d13, None),
        (3.37, 0.46, 1.74013),
        (-48.641, 0.34, None),  # 15
        (INF, 0.46, None),
        (7.898, 0.14, 1.84666),
        (2.35, 0.65, 1.51633),
        (-5.433, d19, None),
        (3.4, 0.63, 1.696797),  # 20
        (-2.112, 0.14, 1.834),
        (-9.719, d22, None),
        (INF, 0.65, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7057828B2/example-1")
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
