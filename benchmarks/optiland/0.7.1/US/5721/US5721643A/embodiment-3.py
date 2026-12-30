"""Zoom lens, 6 elements, 30.8 to 117 mm, f/3.6 to 10.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d12
    1: (2.241, 15.21, 5.616762),
    2: (24.697, 5.718, 35.349872),
    3: (30.171, 3.33, 56.981446),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -0.00015943, 0.0, -4.8147e-06, 0.0, -1.1688e-09, 0.0, 2.3419e-10, 0.0, -2.296e-11, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -9.7377e-05, 0.0, -7.5056e-06, 0.0, 9.6763e-08, 0.0, -1.5924e-09, 0.0, -1.843e-11, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -0.00064739, 0.00043159, -0.00010893, 1.3437e-05, 2.9826e-07, -2.1444e-07, -2.3491e-09, 2.6706e-09, 7.3038e-11, -2.6216e-11, 9.1222e-15, 1.2488e-14, 2.4048e-15, 1.7586e-15),
    10: (0.0, -0.00071805, 0.00027369, -4.0566e-05, -1.7442e-06, 1.2331e-07, 2.2604e-07, -3.6455e-08, 1.7169e-10, 2.6468e-10, -1.3134e-11, -2.3717e-14, 1.2153e-14, 0.0, 3.4663e-16),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-21.347, 3.3, 1.834),  # 1
        (-34.775, 0.1, None),
        (122.277, 4.8, 1.48749),
        (-28.54, d4, None),
        (14.242, 1.75, 1.84666),  # 5
        (12.378, 1.95, None),
        (-70.993, 6.25, 1.48749),
        (-11.078, d8, None),
        (-42.0, 3.85, 1.5834),
        (-16.528, 1.65, None),  # 10
        (-11.35, 0.8, 1.8042),
        (273.334, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5721643A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
