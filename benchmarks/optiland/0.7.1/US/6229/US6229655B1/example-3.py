"""Zoom lens, 6 elements, 5.4 to 10.5 mm, f/2.96 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (13.126, 1.0, 5.837515),
    2: (6.424, 2.495, 5.837481),
    3: (1.5, 4.63, 5.838279),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00019262, 3.4894e-06, 1.2515e-07),
    10: (0.0, 0.00043913, 3.3312e-05, 2.4577e-06),
    12: (0.0, -0.0022305, -1.1486e-05, -1.5332e-05),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.551, 1.213, 1.7545),  # 1
        (6.152, 2.23, None),
        (21.819, 1.4, 1.5251),
        (6.113, 1.835, None),
        (7.256, 2.216, 1.69961),  # 5
        (11.287, d6, None),
        (INF, 1.5, None),
        (5.207, 2.259, 1.61213),
        (-9.24, 0.467, None),
        (-5.774, 1.43, 1.5834),  # 10
        (9.548, 0.601, None),
        (22.409, 1.984, 1.5251),
        (-8.485, d13, None),
        (INF, 3.4, 1.54426),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-3")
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
