"""Eyepiece, 4 elements, 82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (1.193, 1.813),
    2: (0.5, 2.506),
    3: (2.606, 0.4),
}

ASPHERES = {  # surface: K, A4
    1: (0.0, 9.066e-06),
    4: (0.0, 1.273e-05),
    6: (0.0, 1.882e-05),
    8: (0.0, -9.979e-06),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-16.812, 2.0, 1.58547),  # 1
        (-63.479, d2, None),
        (48.814, 3.518, 1.58547),
        (-22.889, d4, None),
        (17.446, 3.371, 1.49176),  # 5
        (-47.478, 1.343, None),
        (-46.345, 1.2, 1.58547),
        (15.409, 15.23, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6253033B1/embodiment-3")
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
