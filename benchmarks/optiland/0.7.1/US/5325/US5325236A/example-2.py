"""Zoom lens, 14 elements, 14.4 to 19.07 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.72  # no value depends on it

POSITIONS = {  # d4, d11, d25
    1: (1.0, 10.5, 41.16993),
    2: (2.98, 4.62, 45.07184),
    3: (3.41, 0.29, 48.97069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.21747e-05, -6.66817e-10, -9.79462e-12, 1.90943e-14),
    23: (0.0, 1.05046e-05, -2.51878e-08, 3.0708e-10, -1.84711e-13),
}  # fmt: skip


def rows(d4, d11, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (54.32, 3.1, 1.6968),  # 1
        (27.059, 11.19, None),
        (84.636, 8.2, 1.60311),
        (123.387, d4, None),
        (72.541, 1.3, 1.6968),  # 5
        (16.611, 10.31, None),
        (-55.899, 1.39, 1.6968),
        (30.424, 6.2, 1.64769),
        (-352.907, 0.2, None),
        (36.715, 1.92, 1.7725),  # 10
        (56.139, d11, None),
        (40.039, 9.13, 1.56732),
        (-12.627, 1.38, 1.804),
        (-17.039, 1.72, None),
        (-13.996, 0.9, 1.804),  # 15
        (-34.952, 0.9, None),
        (INF, 0.9, None),
        (62.354, 9.67, 1.65426),
        (-9.773, 2.41, 1.64769),
        (266.194, 0.76, None),  # 20
        (-73.8, 0.81, 1.84666),
        (27.77, 5.33, 1.51633),
        (-15.402, 0.1, None),
        (131.617, 2.01, 1.7725),
        (-106.08, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5325236A/example-2")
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
