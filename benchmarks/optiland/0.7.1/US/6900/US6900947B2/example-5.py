"""Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.4 to 4.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d18, d22
    1: (14.836, 0.726, 6.703, 1.00618),
    2: (7.674, 11.724, 2.867, 0.9941175),
    3: (0.6, 21.069, 0.595, 1.030663),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.7232e-05, 3.9408e-06, -1.4135e-07, 2.1831e-09),
    2: (0.0, -0.00034005, -5.4077e-06, 1.1468e-07, -2.6766e-08),
    9: (0.0, -0.00018052, -1.3514e-06, -1.5509e-07, 3.5394e-09),
    17: (0.0, 0.00035361, 1.8176e-05, 1.3001e-06, 9.9636e-08),
    18: (0.0, 0.00070533, 3.9821e-05, -1.9361e-06, 3.3293e-07),
}  # fmt: skip


def rows(d7, d14, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (18.302, 0.7, 1.77377),  # 1
        (5.33, 2.312, None),
        (INF, 7.3, 1.84666),
        (INF, 1.058, None),
        (-10.423, 0.7, 1.67003),  # 5
        (12.817, 2.059, 1.834),
        (-14.332, d7, None),
        (INF, 0.1, None),
        (6.792, 1.764, 1.7433),
        (-63.33, 2.457, 1.56883),  # 10
        (-138.507, 0.7, 1.7552),
        (5.578, 0.831, None),
        (17.227, 1.267, 1.713),
        (-23.244, d14, None),
        (-11.747, 0.7, 1.6727),  # 15
        (-169.983, 0.2, None),
        (9.384, 2.179, 1.522),
        (-13.516, d18, None),
        (INF, 1.4, 1.54426),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6900947B2/example-5")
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
