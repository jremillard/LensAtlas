"""Zoom lens, 7 elements, 39.1 to 101.9 mm, f/4.5 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d5, d12, d16
    1: (19.07, 5.154, 11.893, 13.23356),
    2: (11.944, 5.154, 5.893, 32.759295),
    3: (2.1, 1.154, 2.5, 61.464659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -9.3063e-05, -1.0854e-06, -1.7008e-08, -3.1903e-10, -3.7656e-12),
    7: (0.0, -8.705e-05, -1.3431e-06, -2.4187e-08, -8.8723e-11, 1.4126e-14),
    11: (0.0, -1.5039e-05, 5.1153e-07, -1.1113e-08, -1.2675e-10, -7.9311e-13),
    13: (0.0, 4.286e-05, -3.3337e-07, 1.3916e-08, -1.3735e-10, 6.0406e-13),
}  # fmt: skip


def rows(d4, d5, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (76.106, 1.55, 1.744),  # 1
        (16.547, 1.1, None),
        (17.43, 5.5, 1.65446),
        (51.215, d4, None),
        (INF, d5, None),  # 5
        (13.569, 3.65, 1.62041),
        (-1049.395, 0.323, None),
        (-1032.791, 3.55, 1.84666),
        (13.188, 0.8, None),
        (28.688, 3.0, 1.67339),  # 10
        (-22.31, 1.0, None),
        (INF, d12, None),
        (-46.503, 3.8, 1.5834),
        (-17.1, 2.6, None),
        (-11.781, 1.594, 1.72),  # 15
        (-199.744, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539582A/embodiment-5")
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
