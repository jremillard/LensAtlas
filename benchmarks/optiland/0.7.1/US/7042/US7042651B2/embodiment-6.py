"""Zoom lens, 8 elements, 3.33 to 9.26 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d11, d13, d19
    1: (5.38, 0.5, 1.65, 0.4957928),
    2: (2.68, 1.3, 3.55, 0.4915848),
    3: (0.5, 3.35, 3.67, 0.4857138),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00082294, -2.7934e-05, 1.7803e-06),
    5: (0.0, -0.0013734, -3.5501e-05, -5.648e-06),
    7: (0.0, -0.00081868, -0.00015555, -1.9482e-05),
    11: (0.0, 0.012571, 0.0014464, 0.00067097),
    13: (0.0, 0.0013944, -0.0011919, 0.00011486),
    15: (0.0, 0.002563, -3.208e-05, 6.5654e-07),
}  # fmt: skip


def rows(d5, d11, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-10.77, 0.5, 1.6204),  # 1
        (3.36, 0.7, None),
        (7.9, 0.5, 1.4875),
        (5.03, 0.9, 1.7552),
        (15.26, d5, None),  # 5
        (INF, 0.0, None),
        (3.27, 1.12, 1.6204),
        (-10.87, 0.1, None),
        (4.96, 0.96, 1.6204),
        (-5.3, 0.5, 1.74),  # 10
        (4.43, d11, None),
        (-8.17, 0.5, 1.4875),
        (4.54, d13, None),
        (6.79, 1.46, 1.6204),
        (-6.24, 0.1, None),  # 15
        (INF, 1.44, 1.5477),
        (INF, 0.8, None),
        (INF, 0.6, 1.5163),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042651B2/embodiment-6")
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
