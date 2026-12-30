"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.202, 9.954918),
    2: (5.306, 26.22546),
    3: (2.04, 50.122),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 4.1708e-05, 7.2248e-08, -8.0125e-10, -1.2351e-11, 2.3096e-13),
    8: (0.0, 4.1282e-05, 1.7308e-07, -2.9099e-10, -4.209e-11, 3.922e-13),
    10: (0.0, 3.1957e-06, 1.0038e-07, -4.5587e-09, 7.8343e-11, 1.2848e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (24.078, 1.8, 1.5168),  # 1
        (276.227, 0.87, None),
        (-18.044, 1.0, 1.77551),
        (-102.95, 4.675, None),
        (27.314, 3.5, 1.5168),  # 5
        (-16.223, 2.0, None),
        (INF, d7, None),
        (-35.276, 4.0, 1.7552),
        (-28.708, 6.0, None),
        (-10.831, 1.044, 1.7495),  # 10
        (-41.196, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-17")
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
