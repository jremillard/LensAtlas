"""Compact camera zoom, 40 to 60 mm, F/4.5, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (0.96, 25.7, 5.028263),
    2: (10.7, 11.6, 19.179841),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    10: (0.0, -0.002302, 3.496e-05, -1.81e-05, -2.836e-06, 1.198e-07, 2.487e-08, -4.546e-11, -6.322e-11, 4.069e-16),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (28.82, 7.18, 1.755),  # 1
        (-80.82, 1.16, 1.84666),
        (235.19, d3, None),
        (-75.34, 2.02, 1.7552),
        (1366.95, 1.36, None),  # 5
        (-17.11, 6.39, 1.7725),
        (-20.91, 0.76, None),
        (102.44, 1.21, 1.6935),
        (-45.27, d9, None),
        (-16.699, 1.18, 1.7725),  # 10
        (-34.715, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726668A/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
