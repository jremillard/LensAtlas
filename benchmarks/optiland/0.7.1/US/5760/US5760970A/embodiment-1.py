"""Zoom lens, 6 elements, 39.14 to 131.01 mm, f/4.8 to 11.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (3.395, 17.061, 8.500721),
    2: (11.453, 8.494, 33.963472),
    3: (19.236, 2.358, 87.193745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.20357, -1.43712e-06, -6.25696e-08, 1.19722e-09, -1.00521e-11),
    7: (-1.61299, 5.07692e-06, 2.24129e-06, -1.12258e-07, 2.50172e-09),
    9: (-0.22677, 4.73076e-05, -1.82532e-06, 1.07814e-07, -2.25959e-09),
    11: (-0.45924, -4.74635e-05, 1.03391e-07, -1.11913e-09, 2.86572e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (23.936, 4.64, 1.84666),  # 1
        (17.482, 0.1, None),
        (11.704, 2.657, 1.51742),
        (17.834, d4, None),
        (INF, 1.665, None),  # 5
        (-10.533, 2.79, 1.834),
        (-18.674, 0.1, None),
        (37.144, 3.252, 1.48749),
        (-11.07, d9, None),
        (-24.569, 3.627, 1.68893),  # 10
        (-17.249, 0.8, None),
        (-14.586, 1.6, 1.62041),
        (161.088, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760970A/embodiment-1")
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
