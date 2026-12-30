"""Zoom lens, 17 elements, 28.8 to 77.43 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d20, d30
    1: (46.71, 1.8, 10.5, 47.129034),
    2: (14.46, 11.8, 6.06, 51.934644),
    3: (2.24, 21.8, 1.62, 56.750045),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -3.75089e-07, 2.89669e-10, 6.62424e-13),
}  # fmt: skip


def rows(d8, d14, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (72.775, 2.0, 1.7725),  # 1
        (37.706, 9.0, None),
        (-474.784, 4.5, 1.69895),
        (-94.031, 0.12, None),
        (-151.662, 1.8, 1.7725),  # 5
        (60.031, 1.7, None),
        (40.187, 2.9, 1.84666),
        (46.071, d8, None),
        (77.426, 1.5, 1.84666),
        (35.026, 7.0, 1.713),  # 10
        (-89.434, 0.1, None),
        (39.339, 5.5, 1.7725),
        (244.065, 1.5, 1.84666),
        (139.168, d14, None),
        (INF, 1.0, None),  # 15
        (289.33, 4.1, 1.84666),
        (-24.625, 1.1, 1.7725),
        (54.408, 2.8, None),
        (-31.708, 1.1, 1.83481),
        (-632.173, d20, None),  # 20
        (-58.935, 1.2, 1.84666),
        (83.573, 3.8, 1.713),
        (-33.512, 0.1, None),
        (48.387, 1.8, 1.76182),
        (39.391, 3.5, None),  # 25
        (263.616, 2.8, 1.6968),
        (-73.712, 0.1, None),
        (79.107, 4.8, 1.713),
        (-103.977, 1.4, 1.84666),
        (-302.891, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576890A/example-6")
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
