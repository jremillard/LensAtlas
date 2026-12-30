"""Zoom lens, 9 elements, 3.5829 to 9.4598 mm, f/2.8627 to 4.7133. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (0.99716, 7.82632, 6.45682, 1.19392, 1.20299, 0.89977),
    2: (5.27298, 3.54693, 4.63452, 3.03802, 1.19733, 0.88502),
    3: (7.92387, 0.89966, 1.00008, 6.65096, 1.20254, 0.89989),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00068669, -5.0449e-06, 4.935e-08),
    3: (0.0, -0.00023237, -1.7799e-07, 2.6664e-08),
    5: (0.0, 0.0013138, 2.3753e-06, 1.2445e-07),
    6: (0.0, 0.00089175, 4.1528e-06, 1.656e-06),
    10: (0.0, -0.00021575, -6.6772e-06, 5.7579e-07),
    11: (0.0, 0.00068295, -3.6082e-06, 7.5907e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-9.0803, 10.0, 1.68893),  # 1
        (INF, 0.15, None),
        (20.1047, 2.4, 1.8061),
        (-21.5717, d4, None),
        (-7.8993, 0.8, 1.7432),  # 5
        (15.6354, 0.6, None),
        (23.536, 1.5, 1.84666),
        (-38.6762, d8, None),
        (INF, d9, None),
        (6.4319, 2.7996, 1.6935),  # 10
        (-15.9497, 0.15, None),
        (9.9957, 1.9985, 1.6968),
        (-20.3022, 0.7, 1.84666),
        (3.9847, d14, None),
        (7.313, 1.5, 1.6968),  # 15
        (14.1094, d16, None),
        (8.4585, 2.0, 1.58423),
        (INF, 0.7, None),
        (INF, 0.6, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-16")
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
