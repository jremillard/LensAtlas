"""Zoom lens, 7 elements, 28.401 to 54.92 mm, f/4.1 to 7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.5469, 6.864216),
    2: (6.9554, 20.285624),
    3: (3.3906, 36.831776),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.23, 3.267e-05, -1.395e-07, 2.415e-09, -1.632e-11),
    11: (0.63, 3.82e-05, 2.28e-07, -1.741e-09, 4.222e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-87.71, 1.507, 1.7433),  # 1
        (54.241, 6.0278, None),
        (22.1377, 2.6372, 1.62588),
        (-37.7897, 0.7535, None),
        (-15.4057, 3.2023, 1.72342),  # 5
        (13.9738, 2.7628, 1.50137),
        (-18.9375, 0.1256, None),
        (29.4218, 2.386, 1.48749),
        (-17.0143, 1.507, None),
        (INF, d10, None),  # 10
        (-31.1612, 3.3907, 1.7433),
        (-21.0138, 4.6465, None),
        (-10.2781, 1.2558, 1.6516),
        (-76.015, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-3")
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
