"""Zoom lens, 18 elements, 17.51 to 82.45 mm, f/4.1 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.87  # no value depends on it

POSITIONS = {  # d5, d14, d21, d26, d32
    1: (2.6, 19.38, 1.47, 9.94, 36.956104),
    2: (19.38, 7.27, 6.61, 4.8, 45.312249),
    3: (35.18, 1.69, 9.64, 1.77, 48.111412),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-29.7172, 1.3541e-05, -2.4478e-08, -4.0312e-11, 1.7289e-13),
    28: (0.03966, 6.6435e-06, -1.2655e-10, 1.2782e-11, -3.6919e-13),
}  # fmt: skip


def rows(d5, d14, d21, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (142.785, 1.8, 1.84666),  # 1
        (53.29, 7.4, 1.7725),
        (1231.404, 0.12, None),
        (46.025, 4.3, 1.734),
        (97.332, d5, None),  # 5
        (85.432, 0.05, 1.52421),
        (75.79, 1.2, 1.7725),
        (12.401, 5.63, None),
        (-53.76, 1.0, 1.7725),
        (22.931, 0.15, None),  # 10
        (18.706, 5.1, 1.74077),
        (-42.374, 0.6, None),
        (-27.795, 1.2, 1.6968),
        (-515.097, d14, None),
        (INF, 2.5, None),  # 15
        (32.734, 1.2, 1.83481),
        (14.965, 3.0, 1.48749),
        (-56.078, 0.15, None),
        (22.894, 3.11, 1.48749),
        (-22.753, 1.2, 1.84666),  # 20
        (-29.426, d21, None),
        (-51.462, 2.0, 1.84666),
        (-16.056, 0.8, 1.72342),
        (63.175, 4.5, None),
        (-17.145, 1.2, 1.61272),  # 25
        (-29.662, d26, None),
        (97.139, 5.8, 1.58313),
        (-21.571, 0.51, None),
        (1643.873, 4.2, 1.497),
        (-27.147, 1.2, None),  # 30
        (-19.517, 1.5, 1.84666),
        (-40.237, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453642B2/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
