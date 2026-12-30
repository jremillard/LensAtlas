"""Wide-angle lens, 12 elements, 18.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d9, d14
    1: (INF, 11.162, 6.207),
    2: (150.09, 12.13, 5.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.287e-05, -5.973e-08, -2.137e-10, -1.626e-12),
    20: (0.0, 3.443e-05, 1.927e-07, -1.022e-10, 0.0),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (28.393, 1.3, 1.7725),  # 1
        (15.126, 5.928, None),
        (29.221, 1.2, 1.804),
        (15.552, 0.2, 1.527),
        (12.841, 5.525, None),  # 5
        (69.931, 3.329, 1.70756),
        (-149.328, 0.2, None),
        (68.952, 1.3, 1.72916),
        (17.461, d9, None),
        (30.018, 5.357, 1.575),  # 10
        (-38.891, 1.2, 1.804),
        (517.706, 0.2, None),
        (26.637, 5.0, 1.54814),
        (-44.991, d14, None),
        (64.626, 3.917, 1.48749),  # 15
        (-16.052, 1.3, 1.84666),
        (-36.852, 5.047, None),
        (203.557, 1.3, 1.85),
        (18.088, 3.485, 1.58636),
        (-47.442, 36.428184, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6687061B2/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
