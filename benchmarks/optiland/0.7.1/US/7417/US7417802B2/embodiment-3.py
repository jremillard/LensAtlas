"""Zoom lens, 20 elements, 1 to 5.84 mm, f/1.68 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 0.05  # no value depends on it

POSITIONS = {  # d14, d22, d28, d33, d39
    1: (0.29, 9.5, 1.46, 1.42, 0.445368),
    2: (7.25, 2.54, 0.94, 1.94, 0.448401),
    3: (8.58, 1.22, 1.42, 1.46, 0.44321),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (1.55464, -0.00188361, -6.82493e-05, 0.0),
    26: (-1.54951, 0.00133596, 2.64342e-05, -6.62544e-07),
}  # fmt: skip


def rows(d14, d22, d28, d33, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (60.659, 0.94, 1.712995),  # 1
        (9.219, 4.5, None),
        (-48.636, 0.76, 1.638539),
        (25.034, 1.4, None),
        (103.195, 1.9, 1.84666),  # 5
        (-21.633, 4.41, None),
        (19.247, 2.83, 1.603112),
        (-19.247, 0.18, None),
        (-931.793, 0.58, 1.84666),
        (10.24, 0.51, None),  # 10
        (15.325, 1.55, 1.48749),
        (-94.158, 0.06, None),
        (9.951, 1.58, 1.693501),
        (-960.836, d14, None),
        (12.119, 0.29, 1.882997),  # 15
        (2.947, 1.0, None),
        (-40.088, 1.4, 1.805181),
        (-3.447, 0.47, 1.84862),
        (5.933, 0.5, None),
        (5.803, 1.02, 1.60342),  # 20
        (-11.104, 0.23, 1.882997),
        (-16.758, d22, None),
        (INF, 2.01, None),
        (-5.111, 0.23, 1.638539),
        (5.111, 1.14, 1.68329),  # 25
        (-15.68, 1.9, None),
        (79.346, 1.17, 1.43387),
        (-7.368, d28, None),
        (23.538, 0.73, 1.603112),
        (-16.898, 0.06, None),  # 30
        (15.764, 0.29, 1.84666),
        (6.655, 1.58, 1.48749),
        (-10.971, d33, None),
        (13.317, 0.85, 1.48749),
        (-8.206, 0.26, 1.698947),  # 35
        (-32.545, 1.46, None),
        (INF, 5.85, 1.58913),
        (INF, 1.1, 1.51633),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7417802B2/embodiment-3")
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
