"""Zoom lens, 6 elements, 30.5 to 87 mm, f/4.5 to 11.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (4.567, 1.923, 12.092, 6.998),
    2: (11.092, 2.929, 6.087, 21.281),
    3: (18.709, 4.238, 1.0, 45.864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 0.000119488, 2.93708e-07, 3.56719e-09, -2.3916e-11),
    12: (-0.56706, 9.2216e-05, 5.8993e-07, -1.60795e-08, 6.92449e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-24.11, 2.0, 1.84666),  # 1
        (-47.573, 0.1, None),
        (24.424, 2.68, 1.58913),
        (-1958.075, d4, None),
        (39.944, 2.298, 1.84666),  # 5
        (-46.11, 0.2, None),
        (INF, d7, None),
        (-15.35, 1.5, 1.84666),
        (663.553, 2.19, None),
        (41.169, 4.256, 1.51633),  # 10
        (-11.673, d11, None),
        (-12.077, 1.5, 1.51633),
        (55.236, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014265A/embodiment-2")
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
