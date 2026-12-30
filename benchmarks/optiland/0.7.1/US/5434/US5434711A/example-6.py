"""Zoom lens, 5 elements, 39.18 to 102 mm, f/4 to 8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (6.02, 19.47, 9.814688),
    2: (14.61, 10.86, 31.985692),
    3: (18.67, 6.8, 54.139185),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -7.11362e-06, -9.03742e-09, 8.08607e-11),
    3: (0.0, -1.43103e-07, 5.65142e-09, -1.55623e-10),
    5: (0.0, -0.000179668, -3.83094e-07, -4.81017e-08),
    7: (0.0, -3.764e-05, 4.51396e-08, -4.16492e-09),
    9: (0.0, -1.68616e-05, -9.00082e-09, 3.641e-11),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-90.351, 1.5, 1.58547),  # 1
        (85.274, 1.68, None),
        (20.648, 6.0, 1.49176),
        (-111.98, d4, None),
        (-18.874, 1.5, 1.801),  # 5
        (-58.058, 5.5, 1.65844),
        (-11.42, d7, None),
        (-18.548, 1.5, 1.72916),
        (-1921.916, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434711A/example-6")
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
