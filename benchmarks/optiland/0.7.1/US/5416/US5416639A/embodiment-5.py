"""Zoom lens, 16 elements, 21.7 to 49.1 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d17, d23, d29, d31
    1: (24.295, 1.7, 9.348, 0.88, 38.17119),
    2: (10.044, 5.823, 9.115, 11.241, 38.27995),
    3: (1.553, 12.218, 2.87, 19.58, 38.55181),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.751e-05, -1.3193e-08, 5.6055e-11, -7.7772e-14),
    6: (0.0, 8.1144e-06, -2.296e-10, -1.2606e-10, 9.1554e-14),
}  # fmt: skip


def rows(d10, d17, d23, d29, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (177.9797, 1.1, 1.83481),  # 1
        (26.4545, 4.3702, None),
        (137.3708, 3.2516, 1.84666),
        (-216.0576, 0.12, None),
        (-375.6913, 1.1, 1.6968),  # 5
        (20.8564, 3.0928, None),
        (32.7988, 1.1, 1.83481),
        (24.5952, 0.15, None),
        (25.0765, 6.4614, 1.64769),
        (4915.9863, d10, None),  # 10
        (68.2574, 1.4583, 1.804),
        (110.1335, 0.12, None),
        (62.8476, 3.6724, 1.84666),
        (23.5782, 3.382, 1.6968),
        (250.1688, 0.1, None),  # 15
        (24.6446, 3.9206, 1.617),
        (-103.4564, d17, None),
        (INF, 1.0, None),
        (-228.5059, 1.6067, 1.84666),
        (-29.6935, 1.3807, 1.50378),  # 20
        (-20.666, 0.2447, None),
        (-18.859, 1.1, 1.7432),
        (26.0834, d23, None),
        (-180.3876, 3.1619, 1.603),
        (-23.5483, 0.1, None),  # 25
        (1970.0412, 5.2686, 1.497),
        (-16.9041, 0.167, None),
        (-16.837, 1.1, 1.834),
        (-51.9298, d29, None),
        (-92.3954, 3.2285, 1.617),  # 30
        (-38.2959, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5416639A/embodiment-5")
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
