"""Zoom lens, 7 elements, 28.97 to 96.6 mm, f/4.7 to 12.4. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d15
    1: (4.75, 10.27, 6.626669),
    2: (10.58, 5.01, 24.2862),
    3: (16.47, 1.82, 49.1818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.0001308, -3.38e-07, -5.957e-09, 2.6706e-10),
    12: (0.0, 7.9894e-05, 6.1048e-07, -6.2957e-09, 4.2811e-11),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-29.7754, 1.8898, 1.84666),  # 1
        (-52.7649, 0.2006, None),
        (25.5121, 2.9282, 1.51633),
        (-64.0326, d4, None),
        (INF, 1.3, None),  # 5
        (-11.5273, 3.0241, 1.7432),
        (-128.7316, 0.1, None),
        (25.8886, 2.7963, 1.51742),
        (-18.6305, 0.2631, None),
        (-180.6129, 2.712, 1.58313),  # 10
        (-13.5683, d11, None),
        (-23.9631, 2.5, 1.52542),
        (-22.2286, 2.7767, None),
        (-11.9621, 1.6, 1.79952),
        (-196.5289, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6701072B2/embodiment-4")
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
