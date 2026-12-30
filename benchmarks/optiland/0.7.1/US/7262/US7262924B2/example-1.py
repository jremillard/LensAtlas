"""Zoom lens, 5 elements, 6.591 to 18.651 mm, f/3.26 to 5.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 4
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d8, d10, d12
    1: (12.04, 5.23, 4.22, 1.001892),
    2: (4.35, 6.65, 8.11, 1.010362),
    3: (0.89, 6.53, 13.55, 0.996846),
}

ASPHERES = {  # surface: K, A4, A6
    1: (-2.4547, 0.000240366, -2.00042e-07),
    2: (2.04972, -8.55954e-05, 1.27083e-05),
    3: (10.3182, 0.000137505, 6.12849e-06),
    5: (-2.88269, 0.00509961, -0.000122449),
    8: (-3.1101, 0.00860077, 0.000282336),
    9: (0.0, 0.000278356, -1.41086e-06),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-8.116, 0.7, 1.48749),  # 1
        (10.415, 0.3, 1.63555),
        (17.645, d3, None),
        (INF, -0.4, None),
        (4.038, 1.8, 1.801),  # 5
        (-20.533, 0.2, None),
        (42.45, 0.5, 1.92286),
        (4.349, d8, None),
        (70.951, 1.3, 1.7725),
        (-15.868, d10, None),  # 10
        (INF, 1.3, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7262924B2/example-1")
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
