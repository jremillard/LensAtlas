"""Zoom lens, 10 elements, 39.341 to 154.516 mm, f/4.84 to 12.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (2.5, 13.65201, 6.77765),
    2: (12.16724, 6.85601, 27.02242),
    3: (17.11258, 2.68979, 67.0983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.793, 2.2146e-05, 1.7367e-07, -3.1388e-09, -4.0872e-11),
    14: (-18.4524, 2.4464e-05, 1.3026e-07, 4.48e-09, -2.6832e-11),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-36.4108, 1.5, 1.84666),  # 1
        (-56.5926, 0.15, None),
        (29.0859, 3.8, 1.48749),
        (-77.9135, d4, None),
        (-20.0548, 1.5, 1.834),  # 5
        (14.2756, 2.85, 1.72825),
        (-158.9545, 0.15, None),
        (22.6216, 5.6315, 1.80809),
        (15.9458, 2.9, 1.51742),
        (-29.4439, 0.15, None),  # 10
        (55.4112, 2.2, 1.51633),
        (-26.3943, 0.5, None),
        (INF, d13, None),
        (-47.0444, 1.6, 1.801),
        (63.254, 0.29, None),  # 15
        (46.521, 2.8, 1.80809),
        (-103.21, 4.7038, None),
        (-11.1087, 1.68, 1.6968),
        (-55.0157, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433940B1/embodiment-12")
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
