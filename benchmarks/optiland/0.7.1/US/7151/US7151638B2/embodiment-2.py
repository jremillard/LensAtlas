"""Zoom lens, 9 elements, 4.737 to 21.575 mm, f/3.56 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d8, d9, d14, d16, d18
    1: (0.6, 7.709, 3.108, 2.0, 3.652, 0.7996165),
    2: (5.225, 4.171, 1.2, 8.52, 2.578, 0.800285),
    3: (15.097, 1.269, 1.0, 11.831, 2.368, 0.8003694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.000198102, -3.68668e-06, 4.52405e-08, -2.67683e-10),
    8: (0.0, -0.000456912, -2.43635e-06, -7.31048e-07, -1.13163e-08),
    10: (0.0, -0.000728261, 5.77887e-06, 1.03208e-06, -1.81386e-07),
    11: (0.0, 0.000465357, 1.34799e-05, -4.37956e-07, 6.85503e-08),
    15: (0.0, -6.8055e-05, 1.42409e-05, -6.37766e-07, 1.29041e-08),
}  # fmt: skip


def rows(d3, d8, d9, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (20.085, 0.91, 1.92286),  # 1
        (12.792, 4.11, 1.72047),
        (98.998, d3, None),
        (63.441, 0.84, 1.83481),
        (4.533, 2.09, None),  # 5
        (18.494, 2.45, 1.76182),
        (-8.13, 0.74, 1.83481),
        (165.705, d8, None),
        (INF, d9, None),
        (8.333, 2.85, 1.58913),  # 10
        (-10.6, 0.1, None),
        (13.0, 2.42, 1.83481),
        (-4.942, 0.8, 1.69895),
        (4.527, d14, None),
        (12.5, 1.86, 1.58913),  # 15
        (-46.232, d16, None),
        (INF, 0.9, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7151638B2/embodiment-2")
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
