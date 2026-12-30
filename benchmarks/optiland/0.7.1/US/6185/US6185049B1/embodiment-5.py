"""Zoom lens, 5 elements, 23.2 to 65.8 mm, f/5.65 to 9.68. Optiland 0.7.1.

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
    1: (1.3, 8.43, 5.106849),
    2: (6.46, 3.36, 19.237769),
    3: (9.88, 0.87, 32.543927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -3.07057e-05, -1.40534e-05, 1.46019e-06, -6.66143e-08, 1.84667e-09),
    9: (0.0, 0.00023606, -1.34259e-05, 7.57991e-08, 1.9542e-08, -3.846e-10),
    10: (0.3312, 0.000224838, -1.79684e-05, 8.77182e-07, -2.09518e-08, 1.99513e-10),
    11: (0.0, -0.000176321, 1.23555e-06, -6.47524e-09, 7.73139e-12, 5.57564e-14),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-22.259, 0.9, 1.846737),  # 1
        (-35.817, 0.1, None),
        (13.658, 1.97, 1.52513),
        (-203.849, d4, None),
        (INF, 0.6, None),  # 5
        (-7.91, 1.05, 1.48749),
        (-8.799, 1.56, None),
        (97.145, 5.0, 1.48749),
        (-11.514, d9, None),
        (-9.038, 2.5, 1.498923),  # 10
        (33.85, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185049B1/embodiment-5")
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
