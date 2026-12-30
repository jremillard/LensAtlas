"""Zoom lens, 5 elements, 95 to 150 mm, f/8.8 to 13.89. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11
    1: (10.042, 104.043082),
    2: (5.344, 124.235147),
    3: (1.5, 150.321091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    10: (0.0, -2.1198e-05, -1.494e-07, 1.6924e-09, -9.3646e-12, 2.2178e-14, -1.4868e-17, 0.0),
    11: (-1.0, -1.0965e-05, -1.2427e-07, 1.3872e-09, -6.3246e-12, 7.9294e-15, 1.0519e-17, -2.2989e-21),
}  # fmt: skip


def rows(d5, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-78.34, 1.031, 1.58913),  # 1
        (20.77, 3.505, None),
        (25.044, 3.962, 1.5251),
        (84.902, 3.5, None),
        (INF, d5, None),  # 5
        (54.163, 6.088, 1.48749),
        (-45.99, 0.151, None),
        (41.766, 8.088, 1.5168),
        (9521.085, 5.362, None),
        (53.638, 2.905, 1.5834),  # 10
        (22.154, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5875060A/embodiment-4")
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
