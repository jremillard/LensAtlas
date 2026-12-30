"""Compact zoom with a diffractive surface, 39.36 to 125.89 mm, example 1. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11
    1: (17.68931, 8.5),
    2: (6.981, 41.83),
    3: (2.2, 89.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.000293456, -2.01608e-06, 2.29935e-08, 1.76308e-11, -1.5384e-12, 0.0),
    2: (0.0, -0.000258599, -1.73858e-06, 5.45977e-08, -3.9006e-10, 1.55649e-12, 0.0),
    5: (0.0, 3.97545e-09, -3.35484e-11, 4.35752e-12, -1.18204e-13, 7.3289e-16, 0.0),
    7: (0.0, 4.79239e-05, 1.65566e-06, -8.95464e-08, 1.7508e-09, -1.48472e-11, 4.89661e-14),
    8: (0.0, -5.75669e-06, 1.53306e-06, -9.35844e-08, 1.73099e-09, -1.4368e-11, 4.65373e-14),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (34.43778, 2.34531, 1.762),  # 1
        (17.7517, 1.87953, None),
        (131.8254, 6.68204, 1.56384),
        (-13.01744, 0.0, 1001.0),
        (-13.01724, 1.7, None),  # 5
        (INF, d6, None),
        (-83.31846, 4.09863, 1.51633),
        (-23.16017, 3.49462, None),
        (-11.7368, 1.0, 1.6968),
        (-95.27607, 0.0, 1001.0),  # 10
        (-95.2893, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6154323A/example-1")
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
