"""Zoom lens, 8 elements, 28.95 to 68.1 mm, f/5.7 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d10, d16
    1: (11.76, 6.510255),
    2: (5.88, 22.754772),
    3: (2.37, 45.550771),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001428, 1.062e-06, 0.0, 0.0),
    11: (0.0, 5.096e-05, -4.7e-08, 6.049e-09, 1.209e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (67.65, 1.5, 1.6727),  # 1
        (191.92, 1.54, None),
        (-15.88, 1.3, 1.6691),
        (53.28, 1.43, None),
        (37.34, 2.91, 1.51633),  # 5
        (-18.6, 1.04, None),
        (51.78, 0.89, 1.80518),
        (21.55, 3.48, 1.51633),
        (-13.11, 0.7, None),
        (INF, d10, None),  # 10
        (-37.33, 3.91, 1.62004),
        (-13.01, 1.44, None),
        (-11.01, 1.2, 1.6691),
        (-18.62, 2.2, None),
        (-12.65, 1.3, 1.7725),  # 15
        (-142.63, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5844725A/example-4")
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
