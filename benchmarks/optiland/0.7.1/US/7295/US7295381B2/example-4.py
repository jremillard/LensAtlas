"""Zoom lens, 7 elements, 7.6 to 21.6 mm, f/2.9 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.38  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (13.97, 5.34, 5.48, 0.505199),
    2: (4.09, 10.69, 7.27, 0.503718),
    3: (1.7, 20.4, 4.69, 0.502694),
}

ASPHERES = {  # surface: K, A4, A6
    6: (-1.7311, 0.00073101, -1.59673e-07),
    13: (-1.26766, -1.55573e-05, -2.8185e-07),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-47.076, 0.8, 1.622992),  # 1
        (7.227, 1.6, None),
        (7.806, 1.4, 1.84666),
        (10.333, d4, None),
        (INF, 0.5, None),  # 5
        (6.019, 2.5, 1.772499),
        (-22.273, 0.5, 1.647689),
        (4.928, 0.89, None),
        (14.41, 0.7, 1.84666),
        (7.836, 1.55, 1.806098),  # 10
        (-50.12, d11, None),
        (183.007, 1.6, 1.48749),
        (-21.208, d13, None),
        (INF, 2.46, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7295381B2/example-4")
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
