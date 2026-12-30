"""Zoom lens, 10 elements, 1 to 9.9 mm, f/1.6 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d21
    1: (0.15, 3.5, 1.57, 0.6982034),
    2: (2.2, 1.45, 0.89, 1.383154),
    3: (3.4, 0.25, 1.57, 0.7078163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (3.01451, -0.0189148, 0.00326722, -0.00527768, 0.00201088),
}  # fmt: skip


def rows(d5, d11, d14, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (8.1319, 0.2301, 1.84666),  # 1
        (4.4324, 1.0088, 1.51633),
        (-17.0161, 0.0354, None),
        (3.3388, 0.5133, 1.6968),
        (7.0422, d5, None),  # 5
        (5.5115, 0.1239, 1.7725),
        (1.1516, 0.5142, None),
        (-2.0636, 0.1239, 1.6968),
        (1.9461, 0.1947, None),
        (2.5188, 0.3009, 1.84666),  # 10
        (-92.4364, d11, None),
        (INF, 0.1947, None),
        (4.1011, 0.5487, 1.58313),
        (-5.0902, d14, None),
        (5.7893, 0.1062, 1.84666),  # 15
        (1.8449, 0.6195, 1.51633),
        (-9.7958, 0.0265, None),
        (4.5354, 0.4425, 1.49831),
        (-3.7448, 1.2389, None),
        (INF, 0.885, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-12")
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
