"""Zoom lens, 7 elements, 4.85 to 14 mm, f/2.84 to 5.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (12.514, 3.77, 1.361, 1.000999),
    2: (4.847, 9.385, 1.161, 1.00328),
    3: (1.91, 14.681, 1.361, 1.005968),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.68, 9.29638e-05, -3.43351e-06, 3.76793e-07, -1.12877e-08),
    6: (-1.945, -6.63486e-05, -1.90989e-05, 4.36486e-06, -4.84865e-07),
    12: (-3.7, -1.25945e-05, -9.45222e-06, -3.95032e-07, 4.69346e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (133.073, 1.5, 1.80432),  # 1
        (5.265, 2.5, None),
        (9.175, 2.05, 1.92286),
        (17.23, d4, None),
        (INF, 0.6, None),  # 5
        (7.947, 1.8, 1.5145),
        (-16.294, 0.2, None),
        (5.516, 2.25, 1.7859),
        (-8.243, 0.8, 1.72825),
        (3.049, d10, None),  # 10
        (24.708, 2.5, 1.58323),
        (-9.297, d12, None),
        (INF, 1.7, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6757111B2/embodiment-2")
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
