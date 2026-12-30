"""Zoom lens, 6 elements, 39.1 to 131 mm, f/3.62 to 11.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (1.5, 12.702, 8.811676),
    2: (5.73, 8.472, 20.410452),
    3: (12.128, 2.074, 75.66694),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 0.0, 7.1213e-06, 0.0, 9.9367e-08, 0.0, -7.3631e-10, 0.0, -3.5881e-12, 0.0, 4.2528e-14, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, -0.00010518, 0.0, -1.0874e-06, 0.0, 8.7759e-10, 0.0, 6.5258e-11, 0.0, -1.5595e-12, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -8.9939e-05, 0.0, -1.6247e-06, 0.0, 2.3947e-08, 0.0, -2.1136e-10, 0.0, -1.6251e-12, 0.0, 6.5829e-16, 0.0, 5.8947e-17),
    10: (0.0, -0.00051959, 0.00024968, -4.0581e-05, 4.6041e-06, 8.4834e-08, -4.4497e-08, -4.2511e-10, 3.3876e-10, 7.9128e-12, -2.0503e-12, 6.0303e-16, 6.4064e-16, 1.0109e-16, 1.1619e-17),
    11: (0.0, -0.00052687, 0.00013356, -1.2412e-05, -3.0313e-07, 3.8692e-08, 3.975e-08, -6.3909e-09, 1.4162e-10, 3.0611e-11, -1.9509e-12, -1.5678e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-23.671, 1.5, 1.80741),  # 1
        (-34.019, 1.5, None),
        (68.124, 2.0, 1.51823),
        (-65.497, d4, None),
        (19.271, 2.5, 1.84666),  # 5
        (15.46, 4.669, None),
        (93.387, 4.9, 1.5168),
        (-15.313, 2.2, None),
        (INF, d9, None),
        (-28.022, 2.397, 1.5834),  # 10
        (-18.622, 3.186, None),
        (-11.005, 1.0, 1.7725),
        (-65.989, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528429A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
