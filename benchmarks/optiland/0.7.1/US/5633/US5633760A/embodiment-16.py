"""Zoom lens, 7 elements, 28.388 to 54.877 mm, f/4 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.1985, 6.461545),
    2: (6.3465, 20.285913),
    3: (2.5791, 37.48996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.99, 5.275e-05, 6.119e-07, 2.883e-09, 9.026e-11),
    11: (-1.9183, 3.001e-05, 3.118e-07, -1.809e-09, 2.062e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (45.9137, 1.507, 1.7424),  # 1
        (17.0879, 3.1395, None),
        (50.088, 3.3907, 1.62588),
        (-17.9024, 0.9795, None),
        (-11.103, 1.507, 1.80384),  # 5
        (106.4617, 3.3907, 1.56384),
        (-11.5964, 0.2512, None),
        (5111.9225, 2.7628, 1.5186),
        (-15.7397, 1.5729, None),
        (INF, d10, None),  # 10
        (-32.5949, 3.0139, 1.7424),
        (-24.8415, 6.0278, None),
        (-10.9165, 1.507, 1.7481),
        (-37.6591, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-16")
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
