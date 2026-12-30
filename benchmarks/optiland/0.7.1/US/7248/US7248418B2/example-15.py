"""Zoom lens, 9 elements, 6.3 to 18.9 mm, f/2.4 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d10, d17, d19, d21
    1: (0.538, 11.323, 7.713, 0.2, 0.57567),
    2: (4.63, 3.56, 6.817, 4.767, 0.512708),
    3: (2.984, 0.977, 6.255, 9.558, 0.405049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -0.00078721, -3.17e-05, 6.1625e-07, -1.0793e-07),
    15: (0.0, 0.0011193, -3.4844e-05, 1.3647e-06, -9.4562e-08),
}  # fmt: skip


def rows(d6, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (15.924, 0.85, 1.9229),  # 1
        (8.91, 2.5, None),
        (INF, 11.0, 1.804),
        (INF, 0.678, None),
        (-23.391, 1.177, 1.7552),  # 5
        (-11.961, d6, None),
        (-10.497, 0.4, 1.6223),
        (12.206, 0.33, None),
        (11.62, 1.8, 1.8467),
        (59.986, d10, None),  # 10
        (6.292, 3.5, 1.4875),
        (-6.754, 0.38, 1.834),
        (-31.948, 0.2, None),
        (8.673, 2.222, 1.4875),
        (-6.441, 0.085, None),  # 15
        (-18.741, 0.8, 1.834),
        (30.053, d17, None),
        (-4.5, 0.5, 1.834),
        (-10.13, d19, None),
        (INF, 0.6, 1.5163),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-15")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
