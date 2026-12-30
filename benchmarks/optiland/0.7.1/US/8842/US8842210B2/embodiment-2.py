"""Zoom lens, 8 elements, 11.003 to 35.438 mm, f/1.855 to 5.095. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.55  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16, d21
    1: (26.096, 0.7, 5.21, 5.08, 0.026775),
    2: (10.604, 1.9537, 11.744, 4.632, 0.009885),
    3: (2.75, 2.133, 26.173, 3.931, -0.039934),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.80304e-05, 3.48626e-07, -1.63655e-09, 2.42306e-12),
    2: (0.0, -4.34087e-05, 1.4216e-07, 1.04665e-09, -1.2492e-11),
    6: (0.0, -5.02623e-05, 2.00811e-07, -9.38082e-09, 1.97427e-10),
    7: (0.0, 5.26195e-06, 4.88591e-07, -5.23925e-09, 1.75707e-10),
    13: (0.0, -0.00085728, 1.69717e-05, -1.82e-07, 1.26042e-09),
    14: (0.0, -0.00116374, 2.13885e-05, -4.59796e-07, 3.86935e-09),
    15: (0.0, 2.48695e-06, 5.3888e-07, -6.18114e-09, 7.20872e-16),
    16: (0.0, 4.11603e-05, 8.30781e-08, -3.54062e-09, -5.10862e-12),
}  # fmt: skip


def rows(d4, d12, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-104.6241, 0.5, 1.851348),  # 1
        (15.6174, 4.03, None),
        (23.4091, 2.07, 2.0027),
        (45.0, d4, None),
        (INF, 0.0, None),  # 5
        (12.1036, 3.15, 1.77376),
        (114.2156, 0.1, None),
        (16.6038, 3.75, 1.83481),
        (-35.7469, 0.86, 1.74901),
        (7.1463, 2.1, None),  # 10
        (16.6769, 2.5, 1.536),
        (-45.5368, d12, None),
        (16.5975, 1.556, 1.536),
        (7.9469, d14, None),
        (38.6079, 3.5, 1.592014),  # 15
        (-25.4583, d16, None),
        (INF, 0.3, 1.516798),
        (INF, 0.15, None),
        (INF, 0.5, 1.556708),
        (INF, 1.0, None),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8842210B2/embodiment-2")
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
