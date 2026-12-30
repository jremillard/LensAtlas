"""Miniature camera lens, 3 elements, 5.29 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.45556, 0.0027941, 0.0063467, -0.0039078, 0.0015145, -0.00023846),
    2: (-12.154, 0.0043903, -0.0060293, 0.0038119, 0.0, 0.0),
    4: (0.7941, 0.021032, -0.067442, 0.055445, -0.057686, 0.040773),
    5: (-3.0283, -0.12185, 0.061158, -0.027598, 0.0027601, 0.0010413),
    6: (11.544, -0.0049454, -0.0011705, 0.0010029, -0.00026534, 2.058e-05),
    7: (-12.34, -0.028511, 0.0048343, -0.00064832, 4.309e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.178, 1.1, 1.5318),  # 1
    (8.715, 0.24, None),
    (INF, 1.0, None),
    (-1.621, 1.15, 1.5318),
    (-1.072, 0.1, None),  # 5
    (-20.849, 1.37, 1.583),
    (2.116, 0.5, None),
    (INF, 0.5, 1.51633),
    (INF, 0.836771, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486328B2/example-5")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
