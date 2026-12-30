"""Zoom lens, 12 elements, 4.93 to 67.82 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23
    1: (0.55, 19.73, 6.43, 7.981387),
    2: (16.71, 3.57, 2.5, 11.91419),
    3: (19.56, 0.72, 8.98, 5.445654),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.2114, -2.5311e-05, -1.7785e-07, 9.1307e-09, -1.1309e-10),
}  # fmt: skip


def rows(d5, d13, d20, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (46.218, 1.2, 1.84666),  # 1
        (23.729, 4.31, 1.6968),
        (-841.125, 0.17, None),
        (20.216, 2.63, 1.6968),
        (43.36, d5, None),  # 5
        (24.393, 0.7, 1.84666),
        (5.461, 2.75, None),
        (-13.852, 0.6, 1.834),
        (27.358, 0.42, None),
        (12.638, 2.56, 1.92286),  # 10
        (-12.638, 0.18, None),
        (-10.034, 0.6, 1.7495),
        (39.73, d13, None),
        (13.131, 2.19, 1.6935),
        (-47.331, 1.26, None),  # 15
        (INF, 3.67, None),
        (21.536, 0.65, 1.92286),
        (9.461, 0.22, None),
        (12.725, 1.79, 1.48749),
        (-93.334, d20, None),  # 20
        (14.705, 2.18, 1.744),
        (-14.705, 0.6, 1.84666),
        (-58.034, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7031072B2/example-3")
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
