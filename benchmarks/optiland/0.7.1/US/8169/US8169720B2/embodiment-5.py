"""Wide-angle lens with rear focus, 5 elements, 14.21 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.71  # no value depends on it

POSITIONS = {  # object distance, d5, d12
    1: (INF, 5.0, 21.62),
    2: (99.92, 4.315, 23.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.107e-05, -1.744e-07, 4.806e-10, -3.894e-13),
    2: (-0.356, 5.54e-06, -1.066e-07, -2.619e-09, 0.0),
    9: (0.0, -5.265e-05, 1.66e-07, -1.253e-10, -1.523e-11),
    10: (0.704, 7.38e-05, 1.867e-07, 1.317e-09, -3.892e-12),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (45.037, 1.8, 1.68965),  # 1
        (10.366, 16.339, None),
        (26.582, 3.434, 1.883),
        (-213.405, 9.361, None),
        (INF, d5, None),  # 5
        (-15.396, 1.5, 1.71736),
        (28.284, 3.4, 1.72916),
        (-28.284, 0.1, None),
        (30.297, 5.0, 1.497),
        (-15.371, 0.0, None),  # 10
        (INF, 2.45, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8169720B2/embodiment-5")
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
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
