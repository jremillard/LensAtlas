"""Zoom lens, 7 elements, 8.9 to 26.699 mm, f/2.803 to 4.416. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d20
    1: (1.0, 18.799, 15.637, 5.363, 14.952, 1.999671),
    2: (12.535, 7.264, 12.496, 5.029, 18.427, 1.999864),
    3: (16.106, 3.693, 2.0, 7.764, 26.188, 1.998637),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00013295, -4.9679e-07, -9.0848e-10, -4.599e-11),
    14: (0.0, -4.7875e-05, -1.9958e-08, 2.8214e-09, -1.2863e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (43.7492, 5.0, 1.6968),  # 1
        (161.9148, d2, None),
        (24.2833, 1.6, 1.6968),
        (12.8835, 5.2105, None),
        (-57.3267, 1.3, 1.6968),  # 5
        (14.5752, 4.5523, None),
        (17.8323, 2.0, 1.84666),
        (27.1091, d8, None),
        (INF, d9, None),
        (10.7156, 5.0, 1.49241),  # 10
        (-28.6168, 0.15, None),
        (50.124, 1.0, 1.84666),
        (13.1907, d13, None),
        (29.056, 4.5, 1.49241),
        (-19.9778, d15, None),  # 15
        (INF, 1.14, 1.54771),
        (INF, 0.81, 1.54771),
        (INF, 1.0, None),
        (INF, 1.6, 1.514),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6016228A/example-5")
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
