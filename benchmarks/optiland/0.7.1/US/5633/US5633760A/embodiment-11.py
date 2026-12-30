"""Zoom lens, 7 elements, 28.381 to 54.877 mm, f/4 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (11.8149, 7.595537),
    2: (6.1549, 21.591615),
    3: (2.5115, 39.012238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (8.573, 8.933e-05, 2.611e-07, 4.354e-09, 8.326e-12),
    11: (1.633, 4.186e-05, 1.83e-07, 3.808e-11, 2.219e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-82.1543, 1.2558, 1.7424),  # 1
        (21.9911, 0.7535, None),
        (51.5656, 2.386, 1.69895),
        (-22.7131, 1.1302, None),
        (-17.6285, 1.2558, 1.80384),  # 5
        (28.0328, 2.386, 1.48749),
        (-16.0714, 1.1302, None),
        (58.7935, 3.3907, 1.5186),
        (-11.3829, 1.507, None),
        (INF, d10, None),  # 10
        (-34.6664, 3.3907, 1.7424),
        (-24.2026, 5.2744, None),
        (-10.4645, 1.2558, 1.62041),
        (-73.3546, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-11")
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
