"""Zoom lens, 4 elements, 39.3 to 67.9 mm, f/4.1 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (4.036, 17.0, 11.058906),
    2: (5.736, 12.18, 22.894664),
    3: (8.536, 8.434, 37.34902),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (4.8841, -1.4984e-05, 1.8372e-07, -1.6149e-08, 6.9497e-11, 7.0871e-12),
    6: (-1.59057, 4.6413e-06, -2.9499e-07, 5.1868e-09, -1.8063e-11, -4.9386e-13),
    7: (-0.57144, 2.2297e-06, 5.3694e-09, 9.6064e-09, -1.3988e-10, 5.3816e-13),
    8: (-14.569, -1.7159e-05, 4.1785e-07, -1.0944e-09, -1.4183e-11, 6.5682e-14),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (13.265, 2.402, 1.62041),  # 1
        (16.236, d2, None),
        (-30.372, 5.253, 1.8335),
        (-64.733, 5.977, None),
        (41.812, 2.711, 1.5168),  # 5
        (-18.546, d6, None),
        (-27.129, 1.5, 1.729),
        (98.183, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424870A/embodiment-6")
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
