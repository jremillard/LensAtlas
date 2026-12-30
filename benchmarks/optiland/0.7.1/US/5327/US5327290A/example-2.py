"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.172, 10.5561),
    2: (5.294, 26.76693),
    3: (2.04, 50.57456),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (0.6431, 0.0011309, 9.77e-06, 1.4592e-07, 1.4708e-10, 1.6851e-11, 1.2321e-13),
    4: (-9e-05, 0.0018228, 1.5635e-05, 1.717e-07, -1.5512e-09, -5.6544e-12, -5.5094e-16),
    6: (-0.82112, 3.9011e-05, 3.5354e-05, 1.8277e-07, -1.1572e-08, 4.1379e-10, -4.7714e-12),
    8: (0.0, 0.0, 5.7941e-05, 2.8082e-07, 2.4493e-09, -7.4654e-11, 9.174e-13),
    10: (0.0, 0.0, 1.4506e-06, 2.085e-07, -1.3795e-08, 2.8038e-10, -1.2568e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (18.97, 1.8, 1.5168),  # 1
        (586.748, 0.87, None),
        (-21.818, 1.0, 1.77551),
        (390.318, 4.675, None),
        (30.678, 3.5, 1.5168),  # 5
        (-15.945, 2.0, None),
        (INF, d7, None),
        (-47.084, 4.0, 1.7552),
        (-27.13, 4.0, None),
        (-10.117, 1.044, 1.7495),  # 10
        (-50.063, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
