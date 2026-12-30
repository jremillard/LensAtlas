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
    1: (22.723, 102.630748),
    2: (11.05, 118.603764),
    3: (1.5, 139.2389),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    10: (0.0, -2.1166e-05, -1.4783e-07, 1.6889e-09, -9.4046e-12, 2.391e-14, -1.9948e-17, 0.0),
    11: (-1.0, -1.0976e-05, -1.243e-07, 1.3886e-09, -6.2975e-12, 9.3902e-15, 1.1875e-17, -2.7195e-20),
}  # fmt: skip


def rows(d5, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-279.518, 1.058, 1.58913),  # 1
        (25.653, 3.502, None),
        (28.452, 3.91, 1.5251),
        (96.464, 3.5, None),
        (INF, d5, None),  # 5
        (33.827, 6.042, 1.48749),
        (1329.61, 0.1, None),
        (87.396, 8.07, 1.5168),
        (-114.963, 5.405, None),
        (51.597, 2.91, 1.5834),  # 10
        (25.565, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5875060A/embodiment-1")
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
