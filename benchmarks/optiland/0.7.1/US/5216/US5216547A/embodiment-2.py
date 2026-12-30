"""Zoom lens, 7 elements, 36.22 to 67.55 mm, f/4.7 to 7.3. Optiland 0.7.1.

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

POSITIONS = {  # d3, d10, d14
    1: (3.476, 9.904, 9.830253),
    2: (7.724, 5.656, 19.632633),
    3: (11.235, 2.145, 32.642595),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.5274e-05, -1.1449e-07, 3.6893e-09),
    13: (0.0, 5.2742e-05, 4.8466e-08, 1.3957e-10),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (13.545, 1.2, 1.80518),  # 1
        (10.919, 3.62, 1.48749),
        (29.011, d3, None),
        (INF, 2.1, None),
        (-8.861, 1.0, 1.7859),  # 5
        (-16.977, 0.8, None),
        (-28.675, 1.8, 1.51823),
        (-11.268, 0.2, None),
        (INF, 2.3, 1.58913),
        (-16.007, d10, None),  # 10
        (-49.794, 1.4, 1.62041),
        (-70.759, 3.0, None),
        (-16.161, 1.7, 1.56873),
        (221.317, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5216547A/embodiment-2")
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
