"""Zoom lens, 11 elements, 6.5 to 61 mm, f/3.7 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (0.9, 15.2396, 5.79062, 6.49556, 1.301604),
    2: (11.04804, 5.09156, 1.55117, 10.73501, 1.30177),
    3: (13.87679, 2.26281, 9.4802, 2.80598, 1.301978),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.5713, 6.7232e-06, 8.6587e-09, 0.0),
    7: (-0.3556, 1.1989e-05, 4.3636e-06, -1.6026e-07),
    13: (-0.8753, -0.00023382, 9.486e-06, -9.8908e-07),
    22: (0.0, -0.00014971, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (25.9116, 1.4, 1.94595),  # 1
        (21.0025, 6.1, 1.49782),
        (347.3024, 0.1, None),
        (17.1452, 4.7, 1.49782),
        (120.0854, d5, None),  # 5
        (1316.3968, 1.0, 1.85049),
        (4.844, 2.2, None),
        (-38.8019, 1.0, 1.883),
        (11.8322, 0.9, None),
        (11.4204, 1.6, 1.94595),  # 10
        (74.3334, d11, None),
        (INF, 0.5, None),
        (5.0459, 2.1, 1.51633),
        (-15.9483, 0.1, None),
        (25.7688, 1.0, 1.83481),  # 15
        (5.4774, 0.7, None),
        (61.0443, 2.0, 1.456),
        (-15.0266, 0.0, None),
        (INF, d19, None),
        (10.2508, 1.0, 2.00069),  # 20
        (6.8801, 3.0, 1.456),
        (-26.6761, d22, None),
        (INF, 1.6, 1.54437),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8040615B2/example-3")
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
