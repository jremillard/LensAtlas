"""Zoom lens, 6 elements, 6.45 to 18.42 mm, f/2.85 to 5.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (13.9, 8.57, 0.63, 0.500328),
    2: (6.26, 9.9, 2.81, 0.511632),
    3: (1.73, 11.84, 6.45, 0.529347),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000333185, -3.54969e-05, 1.86155e-06, -4.76135e-08, 4.68226e-10),
    2: (0.0, -0.000160643, -4.86767e-05, 4.42639e-07, 5.19059e-08, -3.29738e-09),
    5: (0.0, -0.000593994, -4.98541e-07, -1.05538e-06, 0.0, 0.0),
    6: (0.0, 0.00082376, -7.48955e-06, -4.89696e-07, 0.0, 0.0),
    11: (0.0, -0.00454342, -0.000360294, 4.48171e-05, -2.46782e-06, -2.02339e-08),
    12: (0.0, -0.00459875, -8.97768e-05, 1.8736e-05, -1.15922e-06, 1.73283e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (59.258, 0.72, 1.80139),  # 1
        (5.216, 2.45, None),
        (9.915, 1.28, 1.92286),
        (17.609, d4, None),
        (7.164, 1.69, 1.58913),  # 5
        (-9.464, 0.92, None),
        (-34.467, 0.8, 2.1312),
        (16.897, 1.33, None),
        (-14.834, 1.1, 1.51742),
        (-5.805, d10, None),  # 10
        (-23.368, 1.2, 1.5247),
        (46.491, d12, None),
        (INF, 0.64, 1.54892),
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453651B2/embodiment-10")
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
