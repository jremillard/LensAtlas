"""Zoom lens for video cameras, 10 elements, 5.1 to 48.7 mm, f/2.45 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19
    1: (0.5, 9.79, 5.81, 3.7484),
    2: (12.1, 3.88, 6.3, 8.071297),
    3: (20.62, 0.1, 7.84, 11.3272),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 0.000327016, -4.67858e-06, 3.36614e-07, -9.91892e-09, 1.39748e-10),
    12: (0.0, -0.0004285, -5.56963e-06, -2.02536e-07, -9.89528e-08, -1.01218e-10),
    13: (0.0, 0.000456668, -3.40927e-06, -1.19646e-07, -8.4034e-09, -1.30026e-10),
    18: (0.0, -0.00235236, -0.000112583, 3.65821e-06, -7.05064e-07, 3.09184e-08),
    19: (0.0, -0.00202065, -2.45628e-05, -3.074e-06, 4.08089e-07, -1.33815e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (44.002, 0.6, 1.847692),  # 1
        (24.388, 2.67, 1.560764),
        (-401.239, 0.1, None),
        (21.692, 2.17, 1.48749),
        (91.819, d5, None),  # 5
        (46.396, 0.6, 1.48749),
        (5.515, 4.44, None),
        (-5.76, 0.6, 1.7545),
        (15.078, 1.02, 1.7985),
        (-21.876, d10, None),  # 10
        (INF, 0.1, None),
        (5.692, 1.48, 1.676812),
        (-39.99, 0.73, None),
        (21.625, 0.64, 1.848032),
        (4.759, 0.15, None),  # 15
        (5.165, 1.7, 1.48749),
        (-13.351, d17, None),
        (-41.031, 2.0, 1.836392),
        (-44.104, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191895B1/example-4")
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
