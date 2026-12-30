"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (18.055, 8.55, 36.128304),
    2: (8.471, 17.987, 36.129251),
    3: (1.5, 30.951, 36.1325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.5961e-05, -1.526e-07, 1.4008e-09, -4.7044e-12, 1.083e-14),
    3: (0.0, -8.9656e-05, 1.8076e-08, -3.0808e-09, -1.4042e-11, -2.2451e-14),
    4: (0.0, -8.3561e-05, 2.0055e-07, -7.596e-09, 5.7365e-11, -2.2853e-13),
    6: (0.0, -8.3804e-06, -3.1801e-08, 4.1529e-10, -5.6527e-12, 4.6781e-14),
    8: (0.0, 6.5119e-05, 9.9479e-08, -6.0175e-09, -3.0295e-12, -1.5496e-13),
    9: (0.0, 0.0001425, 3.2988e-07, 2.0824e-09, -1.704e-11, -4.0877e-13),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-1834.862, 1.504, 1.765),  # 1
        (18.672, 4.527, None),
        (40.685, 4.067, 1.7552),
        (140.085, d4, None),
        (INF, 3.0, None),  # 5
        (14.143, 6.062, 1.5817),
        (-176.676, 4.309, None),
        (-57.34, 2.873, 1.84666),
        (751.654, d9, None),
        (41.872, 2.0, 1.7552),  # 10
        (34.346, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-26")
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
