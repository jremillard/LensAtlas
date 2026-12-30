"""Zoom lens, 13 elements, 4.03 to 46.18 mm, f/1.83 to 2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d9, d12, d17, d22
    1: (0.9, 4.6, 28.91, 16.78, 2.71),
    2: (15.85, 2.1, 16.46, 12.23, 6.55),
    3: (30.71, 2.1, 1.6, 4.66, 14.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.000500871, 7.43e-06, -2.3e-08, -1.89e-10),
    9: (0.0, -0.000717111, 8e-06, -4.25e-08, -7.75e-10),
    14: (0.0, -9.54e-05, 2.47e-08, 0.0, 0.0),
    15: (0.0, 6.96e-05, 0.0, 0.0, 0.0),
    23: (0.0, -0.000535346, 1.5e-05, 1.1e-07, 0.0),
    24: (0.0, -2.76e-05, 1.04e-05, 3.34e-07, 0.0),
}  # fmt: skip


def rows(d5, d9, d12, d17, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (57.743, 2.0, 1.84666),  # 1
        (34.334, 9.7, 1.48749),
        (533.369, 0.15, None),
        (33.217, 5.4, 1.72916),
        (99.739, d5, None),  # 5
        (401.89, 1.1, 1.72916),
        (7.293, 4.09, None),
        (53.008, 1.1, 1.53368),
        (19.388, d9, None),
        (-14.499, 0.85, 1.618),  # 10
        (152.297, 2.2, 1.94595),
        (-30.595, d12, None),
        (INF, 0.7, None),
        (13.041, 3.2, 1.53368),
        (-19.65, 0.15, None),  # 15
        (66.026, 0.7, 1.84666),
        (17.209, d17, None),
        (20.723, 3.4, 1.713),
        (-33.024, 0.15, None),
        (16.17, 3.8, 1.59551),  # 20
        (-16.17, 0.7, 1.80518),
        (15.688, d22, None),
        (-79.198, 1.6, 1.53368),
        (-13.604, 2.7, None),
        (INF, 1.0, 1.51633),  # 25
        (INF, 0.3, None),
        (INF, 0.7, 1.51633),
        (INF, 0.5, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8941926B2/example-3")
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
