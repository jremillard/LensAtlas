"""Zoom lens, 9 elements, 5.63 to 16.8 mm, f/2.08 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d7, d15, d19, d21
    1: (0.95, 10.69, 2.77, 0.7, 0.59746),
    2: (2.52, 4.61, 0.98, 6.99, 0.616784),
    3: (1.84, 0.8, 0.51, 11.96, 0.635626),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (16.6335, -0.00321818, -0.000186168, 5.40611e-06, -2.02531e-06),
    15: (0.253718, 0.000369525, -0.000149964, 1.1837e-05, -1.34525e-06),
    16: (-5257200.0, 0.00524497, -0.000179913, 7.42054e-05, -3.9418e-06),
    17: (-3877820.0, 0.00424203, 4.38752e-05, 2.06324e-05, 5.70011e-06),
}  # fmt: skip


def rows(d4, d7, d15, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (48.153, 0.8, 1.603112),  # 1
        (11.083, 2.3, None),
        (INF, 10.0, 1.772499),
        (INF, d4, None),
        (199.961, 0.7, 1.772499),  # 5
        (22.845, 1.4, 1.805181),
        (242.865, d7, None),
        (INF, 0.7, None),
        (5.245, 2.0, 1.48749),
        (-35.017, 0.25, None),  # 10
        (-12.568, 1.7, 1.719995),
        (-3.94, 0.6, 1.834),
        (-109.961, 0.5, None),
        (18.634, 2.0, 1.583126),
        (-5.135, d15, None),  # 15
        (151.895, 1.2, 1.749497),
        (121.189, 1.0, None),
        (-3.555, 0.7, 1.729157),
        (-20.295, d19, None),
        (INF, 0.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-4")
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
