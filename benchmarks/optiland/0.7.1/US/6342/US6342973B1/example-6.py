"""Zoom lens, 10 elements, 1 to 24.84 mm, f/1.65 to 2.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.3137, 9.9396, 2.7096, 2.2523, 0.2999331),
    2: (8.7019, 1.5513, 1.3949, 3.567, 0.3000445),
    3: (9.7988, 0.4544, 3.0259, 1.9487, 0.2999543),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.0011657, 0.00020356, -4.4165e-05, 0.0),
    14: (0.0, -0.0041693, 0.00042124, -0.00029889, 5.704e-05),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (20.5891, 0.4131, 1.84666),  # 1
        (10.2009, 1.8002, 1.48749),
        (-45.1884, 0.0826, None),
        (8.917, 1.0794, 1.7725),
        (25.1976, d5, None),  # 5
        (20.4571, 0.2479, 1.834),
        (1.862, 1.0558, None),
        (-4.5386, 0.3841, 1.5168),
        (2.5039, 0.7313, 1.84666),
        (11.4055, d10, None),  # 10
        (5.7775, 0.6146, 1.58313),
        (-33.051, 0.7023, None),
        (INF, d13, None),
        (4.1314, 0.6826, 1.6935),
        (-11.9694, 0.3871, 1.84666),  # 15
        (2.6654, 0.943, 1.62004),
        (-4.5191, d17, None),
        (INF, 0.9672, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6342973B1/example-6")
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
