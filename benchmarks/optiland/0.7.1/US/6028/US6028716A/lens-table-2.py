"""Zoom lens, 6 elements, 28.83 to 102.38 mm, f/3.71 to 10. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6, d9, d11, d13
    1: (1.49, 8.73, 3.06, 2.85, 17.12, 6.348583),
    2: (1.64, 14.26, 7.24, 5.91, 5.44, 36.952461),
    3: (3.36, 0.86, 8.88, 10.58, 4.31, 65.426093),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-22.82, -0.0001474, 1.145e-08, -5.666e-09),
    11: (-0.02726, 6.307e-06, 3.236e-08, -5.515e-11),
    12: (-0.1579, 1.052e-05, 3.604e-08, -9.831e-11),
}  # fmt: skip


def rows(d2, d4, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (519.61, 1.6, 1.80518),  # 1
        (-351.51, d2, None),
        (-112.82, 1.3, 1.49699),
        (28.78, d4, None),
        (13.78, 2.5, 1.49699),  # 5
        (2684.81, d6, None),
        (INF, 1.0, None),
        (-35.81, 2.8, 1.84665),
        (1454.82, d9, None),
        (-317.5, 4.5, 1.77249),  # 10
        (-16.39, d11, None),
        (-15.81, 1.8, 1.63999),
        (-425.93, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028716A/lens-table-2")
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
