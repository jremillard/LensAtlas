"""Zoom lens, 7 elements, 5.76 to 16.13 mm, f/2.9 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (21.74, 7.93, 0.007944561),
    2: (3.36, 18.81, 0.01174183),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (23.07997, 0.0006964052, 8.066175e-05, 1.501386e-06, -5.010894e-06, 3.34934e-07, 4.924292e-08, -7.307155e-09, 3.668512e-10),
    2: (-1.31638, 0.0006740893, 0.000955421, -1.50188e-05, 5.185462e-07, 1.819851e-06, -6.694942e-07, 1.659582e-08, 8.524903e-09),
    6: (-0.623329, 0.0, -6.80861e-05, 0.0, -5.381899e-06, 0.0, -4.454396e-07, 0.0, -1.976232e-08),
    7: (-27.0101, 0.0, -0.000252128, 0.0, 4.946846e-06, 0.0, -1.619543e-06, 0.0, 2.549204e-08),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-77.8625, 1.2, 1.50869),  # 1
        (4.6904, 4.19, None),
        (9.3491, 2.3, 1.76182),
        (13.183, d4, None),
        (INF, 0.3, None),  # 5
        (6.7143, 2.95, 1.50869),
        (-19.4875, 1.25, None),
        (-187.998, 1.04, 1.834),
        (4.933, 3.59, 1.51633),
        (-10.0411, 3.47, None),  # 10
        (-12.3476, 1.03, 1.50869),
        (-15.3094, d12, None),
        (INF, 1.75, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943960B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
