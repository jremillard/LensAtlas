"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (20.444, 48.973329),
    2: (11.213, 60.089863),
    3: (4.5, 75.360353),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.3135e-05, -3.1649e-07, 4.6995e-09, -4.044e-11, 1.6837e-13),
    3: (0.0, -7.6344e-05, -7.4743e-09, -1.8663e-09, -4.4834e-11, -2.1649e-14),
    4: (0.0, -8.1669e-05, 1.5968e-07, -8.0019e-09, 5.277e-11, -3.1965e-13),
    5: (0.0, -1.335e-05, 1.5695e-08, -4.0814e-10, -6.5147e-13, 4.2739e-14),
    7: (0.0, 7.8622e-05, -6.4899e-08, -2.9624e-09, 2.7108e-12, -2.8266e-13),
    8: (0.0, 0.0001421, 2.8449e-07, 2.4053e-09, -1.4097e-11, -3.7986e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (374.883, 1.5, 1.765),  # 1
        (15.931, 4.82, None),
        (49.274, 3.5, 1.7552),
        (-797.518, d4, None),
        (14.464, 6.0, 1.5817),  # 5
        (-154.229, 3.875, None),
        (-50.223, 4.1, 1.84666),
        (1197.246, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-19")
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
