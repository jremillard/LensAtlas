"""Zoom lens, 6 elements, 3.7 to 10.5 mm, f/2.6 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (6.822, 0.5, 0.6909671),
    2: (2.03, 3.806, 0.6669601),
    3: (0.5, 6.822, 0.642051),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00275, -8.62e-05, -1.38e-06, 7.7e-08),
    2: (0.0, 0.000279, 0.000543, 1.71e-05, -4.39e-06),
    3: (0.0, -0.00589, 0.000532, -1.28e-05, -1.01e-06),
    4: (0.0, -0.00633, 0.000355, 5.45e-07, -1.36e-06),
    6: (0.0, -0.00616, -0.00106, -0.000171, -2.27e-05),
    7: (0.0, -0.00605, -0.000774, -0.000158, 8.26e-06),
    10: (0.0, 0.0469, -0.0101, 0.00248, -0.000125),
    11: (0.0, 0.0468, -0.00673, 0.0013, 0.000103),
    12: (0.0, 0.00173, 0.000134, 6.64e-06, -1.93e-06),
    13: (0.0, 0.00372, -0.000363, 8.98e-05, -8.84e-06),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (53.804, 0.8, 1.53048),  # 1
        (3.657, 1.588, None),
        (4.559, 1.454, 1.5834),
        (5.233, d4, None),
        (INF, 0.0, None),  # 5
        (4.408, 1.092, 1.53048),
        (-17.312, 0.3, None),
        (4.493, 1.307, 1.53048),
        (-5.007, 0.5, None),
        (-2.315, 0.8, 1.5834),  # 10
        (11.068, d11, None),
        (6.801, 1.687, 1.53048),
        (-67.629, 0.5, None),
        (INF, 2.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145732B2/example-4")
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
