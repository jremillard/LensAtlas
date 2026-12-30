"""Zoom lens, 6 elements, 39.1 to 86.7 mm, f/3.74 to 8.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (0.86, 15.57, 9.406009),
    2: (0.85, 7.81, 29.204569),
    3: (0.5, 2.86, 57.260238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.5291, -5.3535e-05, -3.6823e-07, 1.8007e-09, -3.922e-11),
    4: (0.0, 1.6946e-05, 4.4124e-07, -1.0783e-08, 1.1085e-10),
    11: (-1.3296, -3.9311e-05, -7.6313e-08, 1.1467e-09, -7.5329e-12),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (35.374, 2.0, 1.49241),  # 1
        (34.027, 3.19, None),
        (-24.873, 2.0, 1.49241),
        (-24.772, d4, None),
        (-146.704, 4.12, 1.80518),  # 5
        (51.193, 5.13, 1.6583),
        (-16.594, 1.0, None),
        (INF, d8, None),
        (-44.43, 3.9, 1.62606),
        (-19.324, 4.0, None),  # 10
        (-13.162, 1.8, 1.6968),
        (342.768, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5850312A/example-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
