"""Zoom lens, 4 elements, 4.5 to 8.5 mm, f/4.0 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d7
    1: (3.002, 1.042),
    2: (1.579, 2.34),
    3: (0.85, 3.655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0029, -0.00262, 0.000973, -0.000113),
    2: (0.0, 0.00332, -0.00519, 0.00273, -0.000444),
    4: (0.0, -0.0117, -0.0015, -0.00502, 0.000786),
    5: (0.0, 0.0291, -0.027, 0.0124, -0.00584),
    6: (0.0, -0.00281, -0.0597, 0.0434, -0.0252),
    7: (0.0, -0.0156, -0.0318, 0.0232, -0.00857),
    8: (0.0, -0.00553, 0.00304, -0.000292, 1.12e-05),
    9: (-0.3, -0.00327, 0.000461, 0.000192, -1.38e-05),
}  # fmt: skip


def rows(d2, d7):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-5.521, 0.8, 1.53048),  # 1
        (12.056, d2, None),
        (INF, 0.0, None),
        (2.239, 1.576, 1.58913),
        (-2.88, 0.63, None),  # 5
        (-19.734, 0.8, 1.80518),
        (2.053, d7, None),
        (125.784, 1.655, 1.5834),
        (-4.91, 0.8, None),
        (INF, 0.3, 1.5168),  # 10
        (INF, 0.5, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7869134B2/example-5")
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
