"""Zoom lens, 10 elements, 29 to 77 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18
    1: (38.13, 2.52, 14.35, 36.913429),
    2: (9.79, 9.71, 7.16, 51.884577),
    3: (1.53, 15.36, 1.51, 63.644531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 4.70896e-06, 1.54255e-08, -3.18991e-11, 2.89932e-14),
}  # fmt: skip


def rows(d5, d11, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (429.731, 1.5, 1.6968),  # 1
        (21.859, 0.2, 1.53256),
        (19.077, 4.0, None),
        (27.825, 3.76, 1.84666),
        (41.44, d5, None),  # 5
        (83.234, 2.44, 1.7725),
        (-61.352, 0.1, None),
        (19.315, 3.46, 1.48749),
        (-107.906, 1.1, 1.80518),
        (51.6, 1.52, None),  # 10
        (INF, d11, None),
        (-61.697, 3.0, 1.84666),
        (-26.158, 1.1, 1.58144),
        (49.258, d14, None),
        (770.778, 3.67, 1.71299),  # 15
        (-26.066, 1.76, None),
        (-16.923, 1.1, 1.80518),
        (-23.852, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5748384A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
