"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10
    1: (11.961, 9.508777),
    2: (7.209, 25.3029),
    3: (4.04, 48.49249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, -5.2378e-06, -1.2372e-08, 2.7882e-10, 0.0, 0.0),
    6: (-1.0, 3.9596e-05, 5.5255e-08, -5.1195e-10, -7.1142e-12, 2.4917e-13),
    7: (0.0, 4.7003e-05, 1.9984e-07, -2.987e-10, -3.8127e-11, 4.0789e-13),
    9: (0.0, 3.3871e-06, 9.6533e-08, -4.6244e-09, -7.9087e-11, 1.4023e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (23.799, 1.8, 1.5168),  # 1
        (281.9, 1.4, None),
        (-18.355, 1.0, 1.77551),
        (-103.438, 4.675, None),
        (28.346, 3.65, 1.5168),  # 5
        (-16.057, d6, None),
        (-38.985, 4.0, 1.71736),
        (-32.892, 6.0, None),
        (-10.697, 1.044, 1.7545),
        (-37.458, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088534A/table-1")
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
