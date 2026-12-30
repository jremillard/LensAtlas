"""Zoom lens, 5 elements, 3.3 to 9.9 mm, f/2.42 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (10.262, 1.5, 2.82842),
    2: (4.257, 4.102, 2.827698),
    3: (0.8, 8.597, 2.824245),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0013393, -5.605e-05, 0.0, 0.0),
    3: (0.0, -0.0041114, 3.5997e-06, 2.2144e-05, 1.6562e-07),
    4: (0.0, -0.004372, 7.1031e-06, 0.0, 0.0),
    6: (0.0, -0.00059316, -2.0585e-05, 6.8505e-06, -4.7182e-07),
    10: (0.0, 0.0036683, 0.00021833, -6.2222e-06, 4.8613e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (30.744, 1.5, 1.7725),  # 1
        (3.062, 2.0, None),
        (194.671, 1.0, 1.84666),
        (-20.325, d4, None),
        (INF, 0.2, None),  # 5
        (4.219, 5.0, 1.58913),
        (-3.288, 0.5, 1.80741),
        (-18.626, 0.56, None),
        (19.998, 1.0, 1.48749),
        (-43.337, d10, None),  # 10
        (INF, 2.85, 1.54426),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-17")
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
