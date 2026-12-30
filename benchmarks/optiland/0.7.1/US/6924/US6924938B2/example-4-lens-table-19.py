"""Zoom lens, 12 elements, 7.699 to 33.105 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19, d21, d25
    1: (1.0, 14.123, 6.74, 3.783, 2.22, 1.95434),
    2: (7.828, 7.295, 3.383, 4.658, 5.874, 0.773177),
    3: (14.072, 1.05, 1.0, 3.582, 9.089, 0.986523),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.273, -3.577e-06, 1.296e-09, -2.017e-10, 8.571e-13),
    6: (378.65, 6.767e-05, -9.957e-07, 1.095e-08, -2.145e-10),
    12: (-2.23, 0.0001111, -3.23e-06, 1.823e-07, -6.12e-09),
    14: (-1.59, -8.528e-05, 6.634e-07, -4.513e-08, 7.328e-10),
    20: (-1.305, -4.698e-05, -2.384e-06, 9.838e-08, -1.359e-09),
}  # fmt: skip


def rows(d5, d10, d13, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (43.559, 1.2, 1.84666),  # 1
        (23.072, 1.758, 1.62041),
        (34.177, 0.1, None),
        (17.934, 2.983, 1.72916),
        (197.504, d5, None),  # 5
        (144.256, 0.8, 1.834),
        (6.811, 2.436, None),
        (-16.739, 0.8, 1.48749),
        (9.138, 2.027, 1.80518),
        (89.18, d10, None),  # 10
        (INF, 1.223, None),
        (11.254, 1.368, 1.48749),
        (32.211, d13, None),
        (10.567, 2.831, 1.48749),
        (-17.288, 0.1, None),  # 15
        (21.737, 0.8, 1.603),
        (11.694, 1.652, 1.487),
        (20.0, 0.978, 1.923),
        (9.504, d19, None),
        (11.96, 7.034, 1.48749),  # 20
        (72.212, d21, None),
        (INF, 0.927, None),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-4-lens-table-19")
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
