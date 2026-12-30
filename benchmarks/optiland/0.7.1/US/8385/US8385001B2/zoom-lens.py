"""Projection zoom lens, 11 elements in five groups. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.94  # no value depends on it

POSITIONS = {  # d4, d10, d12, d19, d32
    1: (17.975, 14.55, 0.25993, 0.25993, 0.0),
    2: (10.509, 10.414, 6.259, 5.247, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.47728e-08, -2.4019e-08, 1.32518e-10, -9.73536e-13, 0.0),
    4: (-7.971, 7.25628e-06, -1.13482e-07, 2.28143e-10, -1.24683e-12, 0.0),
    5: (0.0, -4.37631e-06, -9.8747e-09, 1.133e-10, 0.0, 0.0),
    6: (0.0, -1.89894e-06, -1.33585e-08, 1.15711e-10, 0.0, 0.0),
    13: (-0.569381, 0.000210814, -3.90837e-06, 6.82785e-08, -6.68693e-10, 3.27002e-12),
    14: (8.9571, 0.000168745, -4.51479e-06, 6.82208e-08, -6.82592e-10, 2.59674e-12),
}  # fmt: skip


def rows(d4, d10, d12, d19, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (30.027, 1.494, 1.487),  # 1
        (14.42, 9.644, None),
        (-75.209, 1.9056, 1.531),
        (31.65, d4, None),
        (67.429, 3.967, 1.632),  # 5
        (-76.91, 0.1309, None),
        (51.84, 4.702, 1.7432),
        (-36.46, 1.099, 1.846),
        (-155.83, 2.935, None),
        (INF, d10, None),  # 10
        (35.026, 3.44, 1.487),
        (-95.85, d12, None),
        (80.265, 0.872, 1.632),
        (28.68, 5.95, None),
        (-12.351, 1.097, 1.846),  # 15
        (36.053, 6.42, 1.487),
        (-16.605, 0.1309, None),
        (222.485, 4.526, 1.846),
        (-32.524, d19, None),
        (116.62, 4.19, 1.6204),  # 20
        (-51.458, 3.85, None),
        (INF, 21.0, 1.5168),
        (INF, 1.24, None),
        (INF, 0.55, 1.458),
        (INF, 0.215, 1.51),  # 25
        (INF, 1.9, None),
        (INF, 0.5, 1.458),
        (INF, 0.2, 1.51),
        (INF, 3.087, None),
        (INF, 0.7, 1.458),  # 30
        (INF, 1.2, 1.51),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8385001B2/zoom-lens")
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
