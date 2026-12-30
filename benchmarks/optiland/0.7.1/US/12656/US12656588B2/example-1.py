"""Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/2.01 to 2.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20, d25, d29
    1: (30.599, 25.09, 2.302, 15.568, 1.0, 0.8, 11.91431),
    2: (4.923, 1.0, 27.076, 3.854, 15.0, 23.309, 12.29295),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.878, -3.545002e-05, 3.940472e-08, -2.718503e-11, 7.571079e-15, -2.379045e-18, -2.668105e-21, 2.455242e-24, 1.270225e-26, -1.847579e-29),
    4: (-0.939, -4.219137e-05, 4.95173e-08, -3.833998e-11, 6.852409e-15, 1.238344e-18, 8.143484e-21, 9.57253e-25, -5.566497e-26, 4.280899e-29),
    16: (2.387, 2.546338e-06, 4.995544e-09, 4.707074e-10, -5.274175e-12, 4.665867e-14, -1.367595e-16, 9.456857e-29, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15, d20, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (86.596, 3.133, 1.623),  # 1
        (32.13, 1.563, None),
        (17.271, 2.56, 1.535),
        (13.823, 16.494, None),
        (-102.402, 2.0, 1.497),  # 5
        (94.068, d6, None),
        (259.777, 3.649, 1.7205),
        (-267.783, 0.8, None),
        (78.29, 10.254, 1.762),
        (-53.252, 1.2, 1.7552),  # 10
        (-231.426, d11, None),
        (44.452, 6.848, 1.497),
        (-298.356, d13, None),
        (-102.274, 1.2, 1.5163),
        (41.048, d15, None),  # 15
        (-27.492, 1.4, 1.5831),
        (-80.0, 1.112, None),
        (942.643, 1.2, 1.7552),
        (69.537, 6.334, 1.497),
        (-22.683, d20, None),  # 20
        (-34.35, 1.2, 1.7552),
        (54.017, 6.11, 1.497),
        (-70.335, 0.5, None),
        (174.757, 7.022, 1.7552),
        (-44.562, d25, None),  # 25
        (71.554, 6.062, 1.497),
        (-157.933, 5.1, None),
        (INF, 35.54, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12656588B2/example-1")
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
print(json.dumps(out))
