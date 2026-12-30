"""Zoom lens for a video camera, 8 elements, 7 to 21 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.799, 9.803, 1.0002),
    2: (5.547, 1.625, 4.194, 1.0001),
    3: (9.43, 0.8, 1.135, 1.0002),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.0010702, -1.009e-05, -9.9429e-06),
    17: (0.0, 0.00089388, 1.7305e-05, 1.4902e-07),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (15.0501, 0.8999, 1.84666),  # 1
        (11.5746, 0.3934, None),
        (12.4246, 4.1501, 1.6968),
        (316.9659, d4, None),
        (77.5243, 0.7, 1.6968),  # 5
        (8.2943, 1.2264, None),
        (-37.8002, 0.7, 1.617),
        (7.7514, d8, None),
        (9.253, 1.6, 1.84666),
        (18.9073, d10, None),  # 10
        (INF, 0.7999, None),
        (-75.63, 2.6, 1.72),
        (-8.6215, 0.7, None),
        (-3.9213, 0.7999, 1.80518),
        (-13.3028, 0.0299, None),  # 15
        (16.5212, 3.8, 1.6935),
        (-6.1501, 10.41, None),
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),  # 20
        (INF, 0.45, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315438A/example-7")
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
