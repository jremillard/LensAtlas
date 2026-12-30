"""Zoom lens, 10 elements, 5.06 to 14.37 mm, f/2.8 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d10, d11, d19, d21, d25
    1: (0.733, 7.628, 7.265, 0.8, 2.065, 1.019097),
    2: (5.926, 2.435, 5.006, 3.291, 1.833, 1.018455),
    3: (7.027, 1.334, 0.68, 8.599, 0.85, 1.018245),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00014156785, -4.8834347e-06, -9.5138192e-08, 1.1109682e-08),
    8: (0.0, -0.00080793632, -2.0935607e-05, -1.6351163e-06, 2.9151223e-08),
    20: (0.0, -0.0016345142, 0.00011768259, -9.9086438e-06, 0.0),
    21: (0.0, -0.0011021266, 7.4446434e-05, -7.6965344e-06, 0.0),
}  # fmt: skip


def rows(d6, d10, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (27.135, 0.8, 1.84666),  # 1
        (11.402, 2.55, None),
        (INF, 9.3, None),
        (INF, 0.215, None),
        (22.3, 1.881, 1.7545),  # 5
        (-33.074, d6, None),
        (-15.126, 1.26, 1.522),
        (4.9, 1.234, None),
        (8.789, 1.25, 1.84666),
        (20.658, d10, None),  # 10
        (INF, d11, None),
        (13.178, 1.606, 1.8042),
        (-46.16, 0.1, None),
        (6.395, 4.573, 1.48749),
        (-13.997, 0.01, 1.514),  # 15
        (-13.997, 0.8, 1.84666),
        (4.871, 1.069, None),
        (9.339, 1.657, 1.48749),
        (-74.209, d19, None),
        (13.37, 1.514, 1.5251),  # 20
        (-23.62, d21, None),
        (INF, 1.273, 1.5168),
        (INF, 0.6, None),
        (INF, 0.65, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248293B2/example-2")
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
