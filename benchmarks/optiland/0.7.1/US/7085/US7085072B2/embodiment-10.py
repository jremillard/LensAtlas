"""Zoom lens, 7 elements, 3.333 to 7.7859 mm, f/2.8 to 3.9352. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (7.29784, 3.14566, 1.00104, 0.5),
    2: (4.16653, 5.54896, 1.72905, 0.5),
    3: (0.85, 3.56699, 7.02754, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0011766, -4.8617e-06, -3.3372e-07, 1.2244e-08),
    4: (0.0, -0.0010748, 7.6963e-05, 8.2193e-06, 0.0),
    6: (0.0, 0.00015654, 3.2747e-05, 1.9473e-06, 0.0),
    8: (0.0, 0.00018044, -1.7714e-05, 3.8209e-06, 0.0),
    10: (0.0, -0.0026367, -0.00018042, -4.7846e-05, 0.0),
    12: (0.0, 0.0020298, -0.00019021, -1.3554e-05, 0.0),
    14: (0.0, -0.00041699, -1.0364e-05, -3.3037e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-8.74, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (INF, 0.85, None),
        (-4.36, 0.7, 1.4875),
        (8.18, 1.05, 1.7552),  # 5
        (-120.52, d6, None),
        (INF, 0.0, None),
        (3.93, 1.24, 1.4875),
        (153.51, 1.39, None),
        (5.74, 1.35, 1.6204),  # 10
        (-4.54, 0.7, 1.6477),
        (5.83, d12, None),
        (13.19, 2.55, 1.4875),
        (-17.08, d14, None),
        (INF, 1.44, 1.5477),  # 15
        (INF, 0.2, None),
        (INF, 0.6, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-10")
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
