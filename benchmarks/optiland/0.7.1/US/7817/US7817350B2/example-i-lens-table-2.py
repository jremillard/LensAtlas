"""Zoom lens, 6 elements, 4.75 to 15.92 mm, f/3.33 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (15.79, 2.7, 5.95037),
    2: (6.73, 8.55, 5.335784),
    3: (1.94, 17.88, 4.007005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.681743, -0.000315467, 6.63469e-06, -7.73202e-07, 2.98635e-08, -3.65093e-10),
    3: (-0.444787, -3.41487e-05, 3.22253e-06, -4.91718e-07, 2.06445e-08, -2.57922e-10),
    6: (-0.56273, 0.000184798, 2.79632e-05, -2.4343e-06, -3.7977e-07, 1.26097e-07),
    9: (0.0, -0.000522256, 0.000160055, -0.000121439, 3.54027e-05, -4.08827e-06),
    11: (0.0, 0.000349196, -1.5987e-05, -1.77726e-06, 1.13158e-07, -2.25382e-09),
    12: (0.0, 0.000914216, -5.94809e-05, 8.65461e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (290.544, 1.1, 1.8047),  # 1
        (5.436, 1.696, None),
        (9.716, 1.972, 1.9972),
        (23.479, d4, None),
        (INF, 0.0, None),  # 5
        (4.453, 2.251, 1.8047),
        (-9.203, 0.4, 1.7552),
        (3.869, 0.71, None),
        (14.428, 1.029, 1.52996),
        (-16.526, d10, None),  # 10
        (19.838, 1.608, 1.66547),
        (-29.155, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817350B2/example-i-lens-table-2")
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
