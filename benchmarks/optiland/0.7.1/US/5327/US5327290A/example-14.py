"""Zoom lens, 2 elements, 39.3 to 68.2 mm, f/4.1 to 7.1. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4
    1: (21.499, 12.120889),
    2: (12.608, 31.397719),
    3: (5.855, 56.775208),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5236, -0.00013828, -7.8691e-07, -6.4135e-08, 3.8756e-10, 2.1312e-12),
    2: (0.5669, 4.7838e-05, -4.171e-07, -4.0966e-09, 4.0273e-12, 2.179e-12),
    3: (1.8727, 4.211e-05, -4.0939e-07, 3.0581e-09, -4.4886e-11, 1.6107e-13),
    4: (5.4106, 1.5045e-05, 2.1081e-07, -3.471e-09, 1.113e-11, -9.1588e-15),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 4: radius, thickness, index."""
    return [
        (-45.475, 8.263, 1.4931),  # 1
        (-12.028, d2, None),
        (-40.542, 2.995, 1.60565),
        (101.485, d4, None),  # 4
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-14")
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
