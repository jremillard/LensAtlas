"""Zoom projection lens, 4 elements, 21.1367 to 23.1736 mm, f/2.64 to 2.76. Optiland 0.7.1.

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

POSITIONS = {  # d2, d8
    1: (22.17632, 25.544),
    2: (19.713044, 26.215),
    3: (17.553881, 26.861),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.27771, -7.47e-05, -2.29e-07, 2.6e-09, -5.71e-12, -2.02e-14, 1.19e-16, -1.62e-19),
    2: (-0.75648, -0.00018, -7.48e-07, 5.02e-09, 4.42e-11, -8.83e-13, 4.79e-15, -9.41e-18),
    5: (1.123433, -0.00011, -1.22e-06, -5.44e-08, 4.79e-09, -1.5e-10, 0.0, 0.0),
    6: (28.72098, 3.21e-05, -5.91e-07, 2.04e-08, -2.43e-10, -6.5e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (13.69428, 4.595745, 1.52467),  # 1
        (7.444151, d2, None),
        (25.42443, 4.37612, 1.772499),
        (-163.263, 13.2237, None),
        (-14.1112, 0.652145, 1.84663),  # 5
        (104.4594, 0.807832, None),
        (136.4019, 5.641069, 1.788001),
        (-11.057, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8520315B2/example-2")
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
