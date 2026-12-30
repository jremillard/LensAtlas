"""Viewfinder of the reversed Galilean type, angular magnification 0.516. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11
    1: (2.758, 0.402),
    2: (1.6, 1.56),
    3: (0.442, 2.718),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    12: (0.0, -0.00048949584, -1.5767401e-05, 8.7483941e-07, -1.9593181e-08, 1.9633465e-10, -1.2145846e-12, 4.0950783e-14, -8.2205764e-16, 4.9128065e-18),
    13: (0.0, -0.00050189826, -2.53965e-05, 1.413682e-06, -2.7436206e-08, -2.0846641e-10, 1.922081e-11, -3.3544294e-13, 2.3195722e-15, -4.7719756e-18),
}  # fmt: skip


def rows(d9, d11):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 1.0, 1.9007),  # 1
        (22.5571, 1.97, None),
        (-44.2603, 0.7, 1.883),
        (88.0655, 0.4, None),
        (INF, 7.5, 1.79952),  # 5
        (INF, 7.5, 1.79952),
        (INF, 0.15, None),
        (67.3216, 0.58, 1.98613),
        (29.218, d9, None),
        (25.7876, 3.66, 1.95375),  # 10
        (-33.3649, d11, None),
        (14.3772, 1.0, 1.53389),
        (10.493, 1.3, None),
        (INF, 1.0, 1.491),
        (INF, 15.0, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11546493B2/example-1-observation")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["dioptre_1"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["dioptre_2"] = 1000 / focus(lens)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["dioptre_3"] = 1000 / focus(lens)
print(json.dumps(out))
