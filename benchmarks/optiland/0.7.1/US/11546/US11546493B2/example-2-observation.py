"""Viewfinder of the reversed Galilean type, angular magnification 0.511. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.4537, 0.4146),
    2: (1.4254, 1.4429),
    3: (0.3971, 2.4712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 0.0008376564, -8.8730427e-06, 5.7447627e-08, -2.4177783e-10),
    11: (0.0, 0.00082798383, -7.3546377e-06, 4.0704856e-08, -1.720896e-10),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-91.4232, 2.1289, 1.9007),  # 1
        (19.2288, 1.8416, None),
        (INF, 7.592, 1.70155),
        (INF, 7.592, 1.70155),
        (INF, 0.273, None),  # 5
        (-252.4175, 0.6561, 1.9007),
        (30.5503, d7, None),
        (22.2186, 3.9568, 1.9007),
        (-30.9248, d9, None),
        (-15.4336, 0.6365, 1.63351),  # 10
        (-20.6954, 0.1071, None),
        (INF, 1.0, 1.5168),
        (INF, 17.5, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11546493B2/example-2-observation")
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
