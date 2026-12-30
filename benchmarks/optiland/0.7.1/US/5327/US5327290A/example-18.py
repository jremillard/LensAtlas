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
    1: (9.857, 9.217289),
    2: (5.168, 24.8046),
    3: (2.04, 47.69943),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 3.7578e-05, 7.2107e-08, -6.4255e-10, -1.2552e-11, 2.2453e-13),
    8: (0.0, 4.3632e-05, 2.4093e-07, -4.1143e-10, -4.0459e-11, 4.3122e-13),
    10: (0.0, 5.3459e-06, 1.0294e-07, -4.6518e-09, 7.7993e-11, 1.3476e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (22.226, 1.8, 1.5168),  # 1
        (260.756, 0.95, None),
        (-17.957, 1.0, 1.77551),
        (-63.336, 4.675, None),
        (35.604, 3.5, 1.5168),  # 5
        (-16.184, 2.0, None),
        (INF, d7, None),
        (-34.374, 4.0, 1.7552),
        (-30.29, 6.0, None),
        (-10.772, 1.044, 1.7495),  # 10
        (-39.13, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-18")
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
