"""Zoom lens, 7 elements, 39.129 to 101.69 mm, f/4.6 to 9.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.35, 6.997644),
    2: (7.8, 31.41871),
    3: (2.5, 70.76079),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.64377, 1.52879e-06, -6.91771e-08, 5.44751e-09, -3.38869e-11),
    11: (0.58382, -1.36765e-05, 1.40541e-08, -1.31303e-09, 4.95622e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (19.107, 2.1, 1.58144),  # 1
        (50.837, 1.74, None),
        (-16.414, 1.5, 1.883),
        (22.454, 0.1, None),
        (19.663, 5.0, 1.58913),  # 5
        (-18.564, 0.65, None),
        (66.295, 3.24, 1.58313),
        (-21.374, 0.5, None),
        (INF, d9, None),
        (-109.479, 3.21, 1.70154),  # 10
        (-22.334, 2.78, None),
        (-14.298, 1.5, 1.7433),
        (380.43, 3.33, None),
        (-20.773, 1.5, 1.5168),
        (-31.327, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-21")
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
