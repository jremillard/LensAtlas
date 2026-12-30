"""Zoom lens, 6 elements, 9 to 45 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13
    1: (3.0, 35.597, 10.009, 23.40666),
    2: (22.395, 16.201, 8.583, 24.83231),
    3: (38.333, 0.264, 10.251, 23.16456),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 7.1072e-05, -8.7817e-08, -9.2266e-09),
    7: (0.0, 9.3807e-05, 3.3311e-07, 1.0208e-09),
    13: (0.0, 0.00013354, -2.8718e-07, 5.0394e-08),
}  # fmt: skip


def rows(d4, d8, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (38.1285, 1.9963, 1.80518),  # 1
        (23.8895, 1.205, None),
        (24.8925, 8.4931, 1.60729),
        (-245.3084, d4, None),
        (-29.3545, 0.9996, 1.883),  # 5
        (13.0831, 3.9999, None),
        (-33.062, 2.504, 1.84666),
        (-15.972, d8, None),
        (INF, d9, None),
        (25.6429, 1.0005, 1.84666),  # 10
        (13.0468, 0.5685, None),
        (10.4277, 7.9323, 1.60311),
        (-23.4265, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4925280A/embodiment-7")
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
