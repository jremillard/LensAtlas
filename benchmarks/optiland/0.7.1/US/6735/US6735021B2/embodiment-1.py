"""Zoom lens, 7 elements, 39 to 120 mm, f/5.6 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14
    1: (1.67, 13.4, 8.598319),
    2: (5.3, 7.47, 24.696991),
    3: (8.0, 1.69, 71.307572),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 8.599e-06, -1.556e-07, 0.0),
    11: (0.0, -1.447e-05, 1.655e-06, -5.578e-09),
    12: (0.0, -8.858e-05, 1.346e-06, -6.474e-09),
}  # fmt: skip


def rows(d6, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (16.139, 2.27, 1.49868),  # 1
        (32.056, 1.51, None),
        (-12.893, 1.8, 1.847),
        (-53.925, 0.6, None),
        (-98.89, 2.4, 1.54781),  # 5
        (-12.406, d6, None),
        (26.337, 3.16, 1.49824),
        (-11.661, 1.4, 1.804),
        (-25.327, 1.0, None),
        (INF, d10, None),  # 10
        (-62.385, 2.53, 1.58547),
        (-29.045, 3.97, None),
        (-10.473, 1.5, 1.74701),
        (-49.666, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6735021B2/embodiment-1")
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
