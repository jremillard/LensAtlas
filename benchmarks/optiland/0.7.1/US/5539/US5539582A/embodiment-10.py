"""Zoom lens, 7 elements, 28.8 to 101.8 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (22.827, 14.137, 8.407434),
    2: (15.674, 5.252, 35.056395),
    3: (2.9, 3.1, 67.567136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -3.0969e-05, 3.9646e-07, -3.3033e-08, 5.9062e-10, -5.4401e-12),
    6: (0.0, 3.4361e-05, 2.4315e-10, -1.9905e-08, 3.734e-10, -4.0838e-12),
    12: (0.0, 3.4876e-05, -3.5833e-07, 1.1263e-08, -1.1036e-10, 4.9678e-13),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (606.516, 1.1, 1.78831),  # 1
        (18.77, 2.05, None),
        (20.712, 4.8, 1.74),
        (57.592, d4, None),
        (13.312, 3.8, 1.51728),  # 5
        (4913.039, 0.5, None),
        (-222.676, 4.05, 1.84666),
        (16.928, 1.25, None),
        (26.11, 3.8, 1.66446),
        (-22.108, 1.7, None),  # 10
        (INF, d11, None),
        (-46.71, 4.05, 1.5834),
        (-18.957, 3.5, None),
        (-11.89, 1.0, 1.72),
        (-106.553, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539582A/embodiment-10")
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
