"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (21.229, 8.55, 36.053546),
    2: (9.807, 17.671, 36.054745),
    3: (1.5, 30.202, 36.055563),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.267e-05, -2.4306e-07, 1.9305e-09, -6.1565e-12, 9.8368e-15),
    3: (0.0, -0.00010171, 6.1873e-08, -3.8649e-09, -1.3026e-11, -1.7598e-14),
    4: (0.0, -8.0693e-05, 1.8595e-07, -7.7617e-09, 5.6569e-11, -2.2123e-13),
    6: (0.0, -5.3267e-06, -1.1274e-08, 3.926e-10, -7.047e-12, 6.3046e-14),
    8: (0.0, 6.0099e-05, 1.1833e-07, -7.2284e-09, -5.716e-12, -1.1591e-13),
    9: (0.0, 0.00014385, 3.5073e-07, 2.1307e-09, -1.819e-11, -4.2112e-13),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-102.514, 1.511, 1.765),  # 1
        (21.698, 4.883, None),
        (42.641, 3.982, 1.7552),
        (516.54, d4, None),
        (INF, 3.0, None),  # 5
        (13.837, 6.207, 1.5817),
        (-1302.236, 4.546, None),
        (-53.085, 2.625, 1.84666),
        (575.947, d9, None),
        (33.128, 2.0, 1.7552),  # 10
        (28.028, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-24")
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
