"""Zoom lens, 4 elements, 36.2 to 77.5 mm, f/3.6 to 7.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (13.951, 9.867929),
    2: (7.943, 27.398442),
    3: (3.85, 52.965436),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.04342, -0.00036046, -6.2131e-06, 7.2014e-08, 6.3443e-10, -1.166e-09, -4.3043e-11, -3.9259e-12, -3.6425e-13, -3.4643e-14),
    2: (0.2515, -0.0002968, -4.4849e-06, 7.6943e-07, 9.4109e-08, 6.9823e-09, 2.3641e-11, 9.3349e-15, -1.4338e-13, -2.2658e-14),
    4: (0.1804, 3.6394e-05, -4.5598e-07, 1.3964e-07, 2.5012e-08, 2.3532e-09, 6.4998e-11, 4.0513e-12, 1.9753e-13, 3.9046e-15),
    5: (-0.0233, 7.2747e-05, -5.0282e-06, 6.1192e-07, 4.2032e-08, -2.1139e-09, -5.1894e-11, -2.0801e-12, 2.2556e-13, 6.5815e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (30.322, 2.3, 1.5834),  # 1
        (12.723, 3.875, None),
        (35.181, 4.13, 1.493),
        (-10.98, d4, None),
        (-27.61, 3.68, 1.493),  # 5
        (-20.475, 4.852, None),
        (-10.953, 1.0, 1.72),
        (-34.678, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-31")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
