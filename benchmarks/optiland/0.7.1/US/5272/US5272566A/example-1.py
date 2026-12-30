"""Zoom lens, 8 elements, 36.2 to 101.15 mm, f/4.65 to 6.73. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d15
    1: (4.058, 14.921, 6.999),
    2: (15.078, 7.422, 24.102),
    3: (19.899, 2.0, 54.471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.392e-05, -1.5252e-07, 6.0912e-09, -1.3008e-10),
    11: (0.0, 4.921e-05, 3.5432e-07, -1.222e-08, 1.438e-10),
    12: (0.0, 1.8776e-05, 8.9474e-08, -3.8737e-10, 4.0684e-12),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (25.2651, 1.5, 1.80518),  # 1
        (18.6495, 0.15, None),
        (17.453, 3.0, 1.6968),
        (35.7961, d4, None),
        (-23.3137, 2.0, 1.84666),  # 5
        (-9.8545, 1.2058, 1.8044),
        (249.8531, 0.8, None),
        (INF, 2.474, None),
        (15.0672, 3.0499, 1.80518),
        (8.464, 5.5, 1.617),  # 10
        (-21.5967, d11, None),
        (-18.5056, 3.004, 1.84666),
        (-14.5515, 2.2, None),
        (-12.6494, 1.4, 1.6968),
        (-307.3199, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272566A/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
