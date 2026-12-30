"""Zoom lens, 7 elements, 39.2 to 101.5 mm, f/3.91 to 10.13. Optiland 0.7.1.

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

POSITIONS = {  # d9, d14
    1: (11.18, 12.781356),
    2: (8.32, 21.265954),
    3: (2.13, 68.750919),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.41e-05, 6.894e-07, 6.443e-09, 0.0),
    12: (-0.04134, 8.892e-05, 1.36e-06, -1.373e-08, 2.038e-10),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (22.16, 1.8, 1.51741),  # 1
        (32.05, 1.02, None),
        (-23.99, 1.5, 1.80516),
        (-47.5, 3.28, None),
        (-81.27, 2.0, 1.48749),  # 5
        (-23.77, 0.28, None),
        (-62.51, 3.0, 1.48749),
        (-12.42, 0.5, None),
        (INF, d9, None),
        (-41.4, 3.61, 1.62004),  # 10
        (-15.32, 3.04, None),
        (-9.8, 0.05, 1.52421),
        (-11.6, 1.3, 1.804),
        (-246.24, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687027A/example-1")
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
