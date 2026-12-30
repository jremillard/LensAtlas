"""Zoom lens, 2 elements, 39.3 to 68.2 mm, f/11. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4
    1: (22.269, 11.355173),
    2: (10.239, 35.987938),
    3: (1.103, 68.411519),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5773, -0.00014641, -9.2491e-07, -5.9986e-08, 6.4032e-10, 6.3058e-12),
    2: (0.4823, 3.8426e-05, -4.0152e-07, -2.7019e-09, 1.4298e-11, 1.9323e-12),
    3: (2.0209, 3.535e-05, -4.0566e-07, 3.0804e-09, -4.3954e-11, 1.9676e-13),
    4: (5.9226, 1.0607e-05, 1.7452e-07, -3.0688e-09, 1.0826e-11, -8.7607e-15),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 4: radius, thickness, index."""
    return [
        (-36.353, 9.127, 1.4914),  # 1
        (-11.768, d2, None),
        (-31.942, 5.642, 1.584),
        (-275.664, d4, None),  # 4
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-15")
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
