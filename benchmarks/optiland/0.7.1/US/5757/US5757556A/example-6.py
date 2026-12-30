"""Zoom lens, 6 elements, 31.99 to 74 mm, f/4 to 9.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (11.69, 6.521702),
    2: (5.03, 25.107363),
    3: (1.75, 46.271966),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001323, 7.779e-07, 2.058e-08, 0.0),
    9: (0.0, -1.096e-06, 5.505e-07, -1.631e-09, -1.494e-11),
    10: (0.0, -3.377e-05, 1.094e-07, 1.079e-09, -2.895e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (14.52, 1.5, 1.531717),  # 1
        (17.29, 0.81, None),
        (-103.08, 1.06, 1.658296),
        (187.54, 4.24, None),
        (63.04, 1.12, 1.846659),  # 5
        (21.09, 0.99, None),
        (25.14, 2.97, 1.571351),
        (-12.23, d8, None),
        (-34.61, 2.87, 1.6727),
        (-24.63, 5.42, None),  # 10
        (-11.41, 1.5, 1.712995),
        (-78.31, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757556A/example-6")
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
