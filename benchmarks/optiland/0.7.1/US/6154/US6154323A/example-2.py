"""Compact zoom with a diffractive surface, 39.35 to 126.13 mm, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (16.81796, 8.5),
    2: (6.71325, 40.53),
    3: (2.2, 86.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.000292522, -2.40451e-06, 2.37816e-08, -1.57985e-10, 1.33926e-13, 0.0),
    2: (0.0, -0.00030841, -2.14845e-06, 2.75231e-08, 2.47003e-10, -3.16403e-12, 0.0),
    3: (-0.00632241, -4.71686e-09, 3.4281e-10, -9.66991e-12, 1.06266e-13, 0.0, 0.0),
    7: (28.902, 4.34134e-05, 7.93558e-07, -5.85701e-08, 1.40223e-09, -1.40884e-11, 5.34936e-14),
    8: (0.0, -3.49699e-05, 1.98882e-06, -9.60916e-08, 1.83104e-09, -1.61211e-11, 5.48017e-14),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (19.23881, 2.5, 1.7495),  # 1
        (11.99789, 4.02698, None),
        (67.87361, 0.0, 1001.0),
        (67.87657, 4.09637, 1.51633),
        (-12.29798, 1.7, None),  # 5
        (INF, d6, None),
        (-73.232, 3.2, 1.58144),
        (-26.11312, 4.23647, None),
        (-11.96875, 1.0, 1.72916),
        (-103.16767, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6154323A/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
