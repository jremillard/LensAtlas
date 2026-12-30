"""Zoom lens, 13 elements, 28.8 to 103 mm, f/3.5 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d25
    1: (2.014, 14.581, 6.093, 43.53309),
    2: (13.477, 8.142, 4.215, 55.69836),
    3: (27.014, 1.416, 3.065, 71.44292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.355e-06, -1.877e-08, -5.232e-12, -7.221e-14),
    21: (0.0, 5e-06, 0.0, 0.0, 0.0),
    22: (0.0, 5e-06, 0.0, 0.0, 0.0),
    24: (0.0, -2.159e-05, -3.769e-08, -1.285e-10, 4.333e-13),
}  # fmt: skip


def rows(d5, d12, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (150.0, 1.6, 1.86074),  # 1
        (65.193, 7.5, 1.5168),
        (-201.063, 0.1, None),
        (38.552, 4.7, 1.67025),
        (92.468, d5, None),  # 5
        (50.334, 1.5, 1.74443),
        (11.892, 6.0, None),
        (-30.162, 1.2, 1.77279),
        (21.082, 2.5, 1.86074),
        (89.406, 0.4, None),  # 10
        (26.791, 2.3, 1.86074),
        (47.408, d12, None),
        (INF, 1.5, None),
        (31.603, 4.0, 1.50137),
        (-56.214, 0.1, None),  # 15
        (22.191, 5.0, 1.56384),
        (-24.447, 2.0, 1.8061),
        (39.928, 4.5, None),
        (INF, d19, None),
        (38.981, 2.4, 1.62041),  # 20
        (INF, 0.25, None),
        (INF, 3.2, 1.62041),
        (-25.65, 2.3, None),
        (-27.387, 1.8, 1.85549),
        (-93.762, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973836A/embodiment-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
