"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (23.505, 52.884498),
    2: (12.503, 64.839682),
    3: (4.5, 81.264984),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.7891e-05, -1.1037e-07, 3.8097e-09, -3.3295e-11, 1.8005e-13),
    3: (0.0, -0.00011502, -4.6524e-07, -4.957e-09, -7.5549e-11, -5.7006e-13),
    4: (0.0, -9.0313e-05, -1.5729e-07, -4.2148e-09, 1.7514e-12, -6.2122e-14),
    7: (0.0, 3.224e-05, 2.4784e-07, -8.7517e-10, 1.1275e-12, 4.71e-15),
    8: (0.0, 6.0991e-05, 2.3001e-07, 1.4152e-09, -1.9258e-12, 7.411e-15),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (119.347, 1.5, 1.7425),  # 1
        (17.085, 5.796, None),
        (-50.196, 4.189, 1.75),
        (-33.112, d4, None),
        (16.337, 6.964, 1.5817),  # 5
        (-126.234, 5.45, None),
        (-20.612, 5.8, 1.8335),
        (-35.37, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-22")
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
