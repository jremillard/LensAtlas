"""Zoom lens, 7 elements, 39.33 to 115.83 mm, f/3.81 to 11.22. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (14.49, 7.020741),
    2: (6.66, 30.67339),
    3: (2.11, 71.250841),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (7.5594, -5.6772e-05, -5.287e-07, 7.1209e-09, -8.5759e-11, 0.0),
    9: (8.3394, 1.7453e-05, 9.9323e-08, -2.4666e-10, 3.4004e-11, -3.6578e-13),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-30.0, 1.3, 1.6668),  # 1
        (-69.52, 1.2, None),
        (81.83, 2.3, 1.5842),
        (136.38, 5.61, None),
        (31.24, 1.04, 1.834),  # 5
        (16.0, 4.57, 1.5182),
        (-15.92, 1.0, None),
        (INF, d8, None),
        (-90.3, 2.52, 1.5842),
        (-50.33, 3.85, None),  # 10
        (-90.16, 1.38, 1.6516),
        (-403.64, 4.45, None),
        (-14.12, 1.67, 1.7292),
        (-67.39, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6459536B2/example-3")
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
