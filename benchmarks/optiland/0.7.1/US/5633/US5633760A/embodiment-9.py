"""Zoom lens, 7 elements, 28.388 to 54.875 mm, f/4 to 7.9. Optiland 0.7.1.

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
    1: (12.2468, 7.162197),
    2: (6.3948, 20.986227),
    3: (2.6274, 38.189442),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.989e-05, -1.043e-09, -1.19e-08, 1.632e-10),
    11: (0.0, 6.652e-06, -9.996e-08, -8.917e-10, 2.542e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-44.4733, 1.507, 1.77279),  # 1
        (39.5118, 3.1395, None),
        (17.6256, 3.3907, 1.64831),
        (-45.7168, 1.0046, None),
        (-13.8657, 1.507, 1.80384),  # 5
        (23.9837, 3.3907, 1.51823),
        (-12.3057, 0.2512, None),
        (28.7016, 2.7628, 1.5186),
        (-24.1907, 1.7171, None),
        (INF, d10, None),  # 10
        (-23.2902, 3.0139, 1.7424),
        (-16.5211, 5.2744, None),
        (-11.6765, 1.507, 1.7481),
        (-95.1569, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-9")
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
