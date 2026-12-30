"""Zoom lens, 13 elements, 36 to 131 mm, f/4.6 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d27, d29
    1: (1.5, 17.75, 1.5, 12.013307),
    2: (10.878, 8.155, 14.274, 12.078726),
    3: (17.391, 1.0, 36.213, 12.257203),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -8.9919e-06, -5.5381e-09, -1.6667e-11),
    26: (0.0, -5.425e-06, 5.8051e-09, 4.7074e-10),
}  # fmt: skip


def rows(d6, d14, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (247.9253, 1.8, 1.80518),  # 1
        (64.8293, 1.55, None),
        (279.7489, 3.7, 1.60311),
        (-78.2893, 0.15, None),
        (29.7043, 3.2313, 1.48749),  # 5
        (84.2927, d6, None),
        (-401.7589, 1.38, 1.7725),
        (21.1263, 3.2, None),
        (-81.3436, 1.1, 1.7725),
        (130.7502, 0.15, None),  # 10
        (31.4419, 3.8, 1.80518),
        (-49.8123, 1.0, None),
        (-30.5394, 1.0, 1.8061),
        (479.7419, d14, None),
        (INF, 1.0, None),  # 15
        (23.4154, 5.0, 1.60311),
        (-53.326, 0.15, None),
        (40.9594, 4.4, 1.48749),
        (-33.4096, 0.5, None),
        (-30.4882, 1.1, 1.84666),  # 20
        (-581.3461, 1.0, None),
        (INF, 21.0, 1.51633),
        (INF, 1.0, None),
        (44.3813, 3.0, 1.5927),
        (-136.0514, 4.65, None),  # 25
        (-14.2955, 2.0, 1.7725),
        (-171.5013, d27, None),
        (-143.2098, 5.0, 1.48749),
        (-41.934, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272565A/example-3")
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
