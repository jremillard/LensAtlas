"""Miniature camera lens, 4 elements, 3.79 mm, f/3.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.27045, -0.0055276, -0.0062413, -0.013652, 0.0, 0.0),
    2: (2.5648, 0.077415, -0.058151, 0.0062833, 0.0, 0.0),
    3: (-29.163, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.11861, -0.061422, 0.07474, -0.017604, 0.0, 0.0),
    5: (26.279, -0.069558, 0.055422, -0.015347, 0.0, 0.0),
    6: (-2.6405, -0.076081, 0.061834, -0.018306, 0.010309, -0.0034207),
    7: (-0.63186, 0.10025, 0.023886, -0.0085644, -0.0046728, 0.0016782),
    8: (6.5165, -0.091097, 0.042945, -0.014603, 0.002009, -9.5835e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.816, 0.78, 1.5318),  # 1
    (-3.121, 0.1, None),
    (-6.808, 0.5, 1.583),
    (1.917, 0.32, None),
    (7.068, 1.17, 1.5318),  # 5
    (-1.08, 0.33, None),
    (-1.058, 0.55, 1.5318),
    (11.145, 0.3, None),
    (INF, 0.3, 1.51633),
    (INF, 0.396726, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7535659B2/example-2")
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
