"""Zoom lens, 11 elements, 4.61 to 17.17 mm, f/3.5 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d11, d15, d18
    1: (0.41, 6.16, 6.89, 2.66),
    2: (3.94, 2.63, 3.98, 5.58),
    3: (6.16, 0.41, 0.57, 8.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00049224, 1.2104e-05, -9.2815e-08, 0.0),
    2: (0.0, -0.00075461, 1.2637e-05, -3.5691e-08, 0.0),
    5: (0.0, -0.00036414, 1.6725e-06, -1.7968e-07, 4.375e-09),
    6: (0.0, -8.2666e-05, 4.3306e-06, -2.2578e-07, 5.6079e-09),
    8: (0.0, -0.00074933, -1.1011e-05, 1.8283e-07, 0.0),
    12: (0.0, -0.00010742, 2.919e-05, -7.915e-07, 4.8909e-08),
    13: (0.0, 0.00010446, 2.6386e-05, 0.0, 0.0),
    16: (0.0, -0.00025912, 5.4794e-06, -4.6459e-07, 1.7762e-08),
    23: (0.0, -0.00099858, 2.4656e-05, -1.8181e-06, 4.136e-08),
}  # fmt: skip


def rows(d6, d11, d15, d18):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (28.0, 0.8, 1.9229),  # 1
        (7.919, 2.25, None),
        (INF, 7.4, 1.9037),
        (INF, 0.2, None),
        (8.678, 2.1, 1.6935),  # 5
        (-22.36, d6, None),
        (-20.714, 0.42, 1.8513),
        (5.755, 0.81, None),
        (-22.097, 0.4, 1.883),
        (7.592, 0.85, 1.9229),  # 10
        (396.289, d11, None),
        (10.89, 1.3, 1.7308),
        (-52.416, 0.2, None),
        (INF, 1.5, None),
        (INF, d15, None),  # 15
        (13.813, 2.3, 1.6226),
        (-5.821, 0.4, 1.7618),
        (-11.024, d18, None),
        (-15.516, 0.42, 1.9229),
        (25.236, 1.6, None),  # 20
        (9.563, 2.1, 1.4849),
        (-36.519, 3.7, None),
        (65.651, 1.0, 1.525),
        (-100.0, 2.1, None),
        (INF, 0.5, 1.5567),  # 25
        (INF, 1.0, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995284B2/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
