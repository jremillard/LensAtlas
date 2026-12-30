"""Zoom lens, 7 elements, 29.02 to 53.91 mm, f/4.63 to 7.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (8.1, 9.731628),
    2: (2.94, 34.20918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.72537553, 0.00017611837, 1.6135279e-06, -3.9297525e-08, -1.4670743e-09),
    2: (0.0010682, 0.00047943595, 5.5145925e-06, 8.5799181e-08, -1.4859383e-09),
    9: (-0.10714855, 0.0001988496, 3.3184114e-06, -1.6104725e-08, 2.5033932e-10),
    10: (-0.00116715, 7.1462984e-05, 9.6859141e-07, 1.7435756e-08, -5.5237571e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-32.331, 1.42, 1.805),  # 1
        (500.007, 0.68, None),
        (-30.515, 1.1, 1.485),
        (20.313, 2.46, 1.55616),
        (-29.264, 1.15, None),  # 5
        (50.0, 3.07, 1.48749),
        (-9.23, 0.8, None),
        (INF, d8, None),
        (-54.583, 1.8, 1.4902),
        (-67.319, 0.4, None),  # 10
        (-58.164, 1.85, 1.71564),
        (-34.898, 3.45, None),
        (-8.031, 1.1, 1.805),
        (-22.526, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5864435A/example-3")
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
print(json.dumps(out))
