"""Compact zoom with a diffractive surface, 39.34 to 126.06 mm, example 4. Optiland 0.7.1.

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

POSITIONS = {  # d8, d13
    1: (15.85172, 8.5),
    2: (6.4179, 40.14),
    3: (2.2, 85.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.000289831, -2.22516e-06, 2.48012e-08, -1.00512e-10, -5.26201e-13, 0.0),
    2: (0.0, -0.000280786, -2.06248e-06, 4.0618e-08, 9.62828e-11, -3.81457e-12, 0.0),
    5: (0.0, 4.95144e-09, -2.35989e-10, 8.84465e-12, -1.11437e-13, 0.0, 0.0),
    9: (6.0886, 6.91205e-05, 4.14044e-07, -5.08179e-08, 1.35899e-09, -1.38032e-11, 5.27927e-14),
    10: (0.0, -2.31922e-05, 1.66104e-06, -9.16356e-08, 1.80389e-09, -1.60924e-11, 5.56586e-14),
    11: (0.0, -2.31925e-05, 1.66111e-06, -9.16395e-08, 1.80393e-09, -1.60924e-11, 5.56572e-14),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (24.93378, 2.5, 1.7495),  # 1
        (14.52044, 2.13251, None),
        (23.68137, 1.5, 1.52542),
        (23.68911, 0.0, 1001.0),
        (23.68975, 1.0, None),  # 5
        (79.31825, 3.19253, 1.56384),
        (-13.0868, 1.7, None),
        (INF, d8, None),
        (-46.28467, 3.2, 1.52542),
        (-21.90258, 0.0, 1001.0),  # 10
        (-21.90309, 4.12375, None),
        (-10.84945, 1.0, 1.6968),
        (-56.22159, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6154323A/example-4")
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
