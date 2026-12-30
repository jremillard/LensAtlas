"""Zoom lens, 9 elements, 4.1315 to 11.8991 mm, f/2.8661 to 4.479. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (0.99807, 6.71926, 5.47873, 1.2488, 1.19661, 0.8994),
    2: (4.10376, 3.61353, 3.35044, 3.36864, 1.20061, 0.90452),
    3: (6.81795, 0.89929, 0.99886, 5.72664, 1.1988, 0.89903),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0015457, -2.1891e-05, 4.2528e-07),
    3: (0.0, -0.0007412, 5.8864e-06, -6.182e-08),
    5: (0.0, 0.0014436, -2.6891e-05, 1.0886e-07),
    6: (0.0, 0.00043868, 1.0451e-05, -2.6331e-06),
    10: (0.0, -0.00064968, -1.2389e-06, -1.7631e-06),
    11: (0.0, -2.9795e-05, -7.8603e-06, -7.1614e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-6.7689, 7.2, 1.84666),  # 1
        (INF, 0.15, None),
        (8.8567, 2.4, 1.8061),
        (-23.1719, d4, None),
        (-8.5533, 0.8, 1.7432),  # 5
        (6.2701, 0.6, None),
        (9.556, 1.4, 1.84666),
        (413.6157, d8, None),
        (INF, d9, None),
        (8.704, 5.507, 1.6935),  # 10
        (-8.5323, 0.15, None),
        (11.198, 2.7843, 1.51742),
        (-5.665, 0.7, 1.84666),
        (5.8327, d14, None),
        (9.2482, 2.1, 1.51742),  # 15
        (78.4872, d16, None),
        (10.0989, 1.6, 1.58423),
        (INF, 0.7, None),
        (INF, 0.6, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-15")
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
