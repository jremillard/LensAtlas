"""Zoom lens, 9 elements, 6.3 to 18.9 mm, f/2.5 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d9, d16, d18, d20
    1: (0.672, 7.683, 5.545, 0.596, 0.683636),
    2: (2.516, 2.108, 4.82, 5.051, 0.622848),
    3: (0.408, 0.2, 4.479, 9.409, 0.516796),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.000475, 1.1886e-05, -2.2869e-06, 2.3746e-07),
    13: (0.0, -0.0010867, -5.828e-05, -7.2467e-06, 1.2741e-07),
    14: (0.0, 0.00089802, -6.8994e-05, 1.169e-06, -1.7331e-07),
    16: (0.0, 0.001033, 5.9134e-05, 2.8816e-06, -7.2933e-07),
}  # fmt: skip


def rows(d6, d9, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (20.645, 0.9, 1.9229),  # 1
        (9.782, 1.7, None),
        (INF, 10.5, 1.804),
        (INF, 0.347, None),
        (-50.851, 0.979, 1.8467),  # 5
        (-17.125, d6, None),
        (-11.058, 0.55, 1.7015),
        (7.116, 1.577, 1.8467),
        (67.121, d9, None),
        (5.278, 3.26, 1.4875),  # 10
        (-5.803, 0.3, 1.834),
        (-89.923, 0.2, None),
        (6.225, 2.332, 1.4875),
        (-5.699, 0.069, None),
        (28.539, 0.801, 1.834),  # 15
        (8.006, d16, None),
        (-5.316, 0.5, 1.8348),
        (-24.116, d18, None),
        (INF, 0.6, 1.5163),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-17")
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
