"""Zoom lens, 5 elements, 36 to 68.6 mm, f/3.57 to 6.81. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11
    1: (12.407, 7.106802),
    2: (7.159, 19.79564),
    3: (3.5, 36.65199),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-0.004, 0.0, -0.00024279759, 0.0, -3.9296531e-07, 0.0, 6.8863972e-10, 0.0, -2.5225397e-10, 0.0, 4.0201387e-12, 0.0, 0.0),
    2: (0.0, 0.0, -0.00021274712, 0.0, 1.5034135e-06, 0.0, -5.9831747e-08, 0.0, 1.2386784e-09, 0.0, -8.3577193e-12, 0.0, 0.0),
    8: (0.0, 5.4419114e-05, 4.8059016e-05, 3.0448522e-06, -3.0343573e-07, -3.6342435e-08, 2.6691497e-08, -1.9327248e-09, -1.7101988e-11, -1.2610123e-12, 4.7962514e-13, 0.0, 1.2987522e-15),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (41.0, 2.485, 1.84506),  # 1
        (23.818, 3.803, None),
        (4874.482, 3.854, 1.5168),
        (-12.949, 1.261, None),
        (INF, 1.261, None),  # 5
        (37.895, 2.028, 1.5168),
        (90.0, d7, None),
        (-33.818, 3.397, 1.5251),
        (-22.227, 5.042, None),
        (-10.594, 1.261, 1.713),  # 10
        (-42.637, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101045A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
