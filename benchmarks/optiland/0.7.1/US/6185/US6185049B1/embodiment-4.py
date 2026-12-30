"""Zoom lens, 5 elements, 23.2 to 87.8 mm, f/5.65 to 10.75. Optiland 0.7.1.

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
    1: (1.3, 9.45, 5.388095),
    2: (6.99, 4.35, 19.199328),
    3: (11.06, 0.755, 47.391205),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 5.38703e-05, -9.65311e-06, 1.79961e-06, -8.73946e-08, 1.38291e-09),
    9: (0.0, 0.000428842, -1.45699e-05, 9.76448e-07, -2.18385e-08, 2.73075e-10),
    10: (0.3852, 9.79508e-05, -1.3413e-05, 6.10524e-07, -1.18911e-08, 9.06836e-11),
    11: (0.0, -0.000316318, 3.19688e-06, -2.35818e-08, 9.10956e-11, -1.13535e-13),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-27.003, 0.8, 1.835026),  # 1
        (-39.968, 0.1, None),
        (12.788, 5.26, 1.48749),
        (79.382, d4, None),
        (INF, 1.26, None),  # 5
        (-7.08, 0.8, 1.487762),
        (-11.83, 0.2, None),
        (35.353, 4.03, 1.48749),
        (-8.487, d9, None),
        (-9.916, 1.0, 1.48749),  # 10
        (25.022, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185049B1/embodiment-4")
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
