"""Wide-angle lens, 10 elements, 0.791 mm, f/3.5909 to 3.6685. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.039  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (12.5, 0.23, 1.30502),
    2: (2.1, 1.06652, 0.4685),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.9776, -0.0088118, 0.068995, 0.0),
    8: (0.0, -0.00091674, 0.031219, -0.008505),
    10: (0.0, -0.010574, -0.060806, 0.0),
    11: (0.0, 0.0026851, -0.065815, 0.0),
    18: (0.0, 0.0090488, -0.011887, 0.0),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.25, 1.883),  # 1
        (0.8692, 0.588, None),
        (INF, 0.4, 1.494),
        (INF, 0.0878, None),
        (-9.0618, 0.25, 1.816),  # 5
        (1.0427, 0.7558, 1.80518),
        (17.0221, d7, None),
        (3.0758, 0.4338, 1.8061),
        (3.658, d9, None),
        (2.1247, 0.6051, 1.72916),  # 10
        (9.877, 0.1, None),
        (INF, 0.1, None),
        (2.463, 0.3572, 1.74951),
        (0.9957, 1.5342, 1.497),
        (-4.3095, 0.4, None),  # 15
        (3.5884, 0.3, 1.834),
        (1.5227, 0.5851, 1.497),
        (-405.913, 0.6, None),
        (3.5202, 0.6, 1.53172),
        (INF, 2.4, 1.51633),  # 20
        (INF, 0.026, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12085707B2/example-10")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
