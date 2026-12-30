"""Zoom lens, 6 elements, 5.43 to 10.34 mm, f/2.88 to 3.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (12.05, 2.22, 6.0, 0.9351442),
    2: (6.12, 2.84, 7.66, 0.9343647),
    3: (2.33, 3.05, 9.73, 0.935463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.26263, 0.00259377, -5.89036e-05, 1.17539e-06, -4.95432e-09),
    6: (-0.0456915, -0.000260002, -1.5488e-05, -6.2798e-06, 4.305e-07),
    9: (0.0, 0.00234846, 0.000350345, -9.80826e-05, 1.42504e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (116.419, 1.2, 1.80238),  # 1
        (4.201, 1.44, None),
        (7.675, 1.6, 1.84666),
        (28.541, d4, None),
        (INF, 0.7, None),  # 5
        (4.413, 2.0, 1.7433),
        (-25.261, 0.2, None),
        (273.988, 0.7, 1.83243),
        (4.671, d9, None),
        (70.604, 1.2, 1.603112),  # 10
        (-8.797, d11, None),
        (INF, 2.5, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6836375B1/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
