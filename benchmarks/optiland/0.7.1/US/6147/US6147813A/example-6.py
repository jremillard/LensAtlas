"""Zoom lens, 3 elements, 28 to 52.64 mm, f/6.73 to 12.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (21.2939, 5.149994),
    2: (14.9301, 18.32179),
    3: (10.8678, 34.12907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-15.16338, -0.00102141, 9.15998e-06, -9.12082e-07, 3.75789e-08),
    3: (119.9333, 0.000333329, -2.00134e-05, 1.10457e-06, -1.10016e-07),
    5: (0.056179, -2.09348e-05, -4.74971e-07, 1.08695e-08, -3.66632e-11),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-20.6222, 1.94774, 1.749145),  # 1
        (61.8776, 0.449494, None),
        (47.4541, 3.0, 1.55994),
        (-7.9449, d4, None),
        (-12.7133, 1.0, 1.487),  # 5
        (-361.145, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6147813A/example-6")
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
