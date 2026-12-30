"""Zoom lens, 8 elements, 4.63 to 22.16 mm, f/2.86 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (16.21, 2.9, 3.03),
    2: (4.56, 10.89, 1.95),
    3: (0.2, 20.93, 2.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000357128, -6.63505e-06, 2.50508e-08, 3.08729e-10),
    2: (0.0, -5.36474e-07, -8.93302e-06, -1.17768e-07, -9.55808e-09),
    5: (0.0, -8.47352e-05, 3.01885e-06, 2.88087e-06, 0.0),
    6: (0.0, 0.000880509, 5.47311e-05, 2.98587e-07, 4.79526e-07),
    13: (0.0, -0.00100016, -8.62351e-05, 8.9071e-06, -8.22775e-08),
    14: (0.0, -0.000269125, -7.45922e-05, 4.54677e-06, 6.88885e-08),
    15: (0.0, 0.000528228, -0.000124484, 5.0756e-06, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-47.643, 0.85, 1.85135),  # 1
        (6.135, 1.68, None),
        (10.167, 1.8, 2.00178),
        (22.997, d4, None),
        (4.84, 1.8, 1.58313),  # 5
        (11.243, 0.1, None),
        (6.567, 1.2, 1.883),
        (16.755, 0.6, 1.92286),
        (4.166, 0.5, None),
        (10.589, 1.0, 1.6727),  # 10
        (-23.507, 0.5, None),
        (INF, d12, None),
        (-16.664, 1.7, 1.55332),
        (-7.149, d14, None),
        (-9.621, 0.85, 1.5254),  # 15
        (-17.144, 0.3, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8154648B2/example-1")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
