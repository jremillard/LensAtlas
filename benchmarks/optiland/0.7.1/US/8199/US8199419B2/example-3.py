"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d15, d19
    1: (1.476, 0.117, 0.068, 0.0009479767),
    2: (1.049, 0.283, 0.329, 0.001059939),
    3: (1.476, 0.109, 0.077, 0.0001186315),
    4: (1.049, 0.271, 0.341, 0.0008432151),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, -0.043801, 1.3771, -0.50361, -1.206, 0.54892, 1.6267, -1.2006, 0.2037),
    4: (0.0, -0.011271, 1.1502, -0.058527, -0.82654, -0.79813, 0.92505, 2.8808, -2.2908),
}  # fmt: skip


def rows(d4, d9, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-15.274, 0.076, 1.4875),  # 1
        (1.182, 0.106, None),
        (-9.516, 0.174, 1.5101),
        (4.285, d4, None),
        (2.449, 0.186, 1.7859),  # 5
        (-7.705, 0.191, None),
        (INF, 1.404, None),
        (8.81, 0.146, 1.6968),
        (-1.952, d9, None),
        (-1.259, 0.054, 1.8052),  # 10
        (3.569, 0.069, None),
        (-2.749, 0.278, 1.6968),
        (-1.728, 0.337, None),
        (10.852, 0.297, 1.497),
        (-1.776, d15, None),  # 15
        (1.869, 0.238, 1.6516),
        (18.494, 0.742, None),
        (INF, 1.209, 1.5163),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8199419B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
