"""Zoom lens, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d22
    1: (0.17, 2.46, 0.75, 0.17, 0.7794769),
    2: (1.59, 1.04, 0.41, 0.52, 0.7733845),
    3: (2.53, 0.1, 0.76, 0.17, 0.8008923),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.27736, 0.00921876, 0.00100869, 0.0),
    17: (0.0428007, -0.0240038, 0.0108291, 0.0),
    18: (-35.7091, -0.00156404, 0.0645822, 0.0),
    20: (-62.8598, 0.176148, -0.128981, -0.122038),
}  # fmt: skip


def rows(d5, d11, d14, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (12.939, 0.17, 1.846659),  # 1
        (3.198, 1.12, 1.772499),
        (-34.756, 0.04, None),
        (3.098, 0.54, 1.834),
        (7.669, d5, None),  # 5
        (7.434, 0.12, 1.77249),
        (0.938, 0.41, None),
        (-1.654, 0.12, 1.696797),
        (2.011, 0.21, None),
        (2.401, 0.28, 1.846659),  # 10
        (18.973, d11, None),
        (1.54, 0.54, 1.583126),
        (106.655, 0.17, None),
        (INF, d14, None),
        (1.628, 0.12, 1.922862),  # 15
        (0.949, 0.0, None),
        (0.958, 0.76, 1.6691),
        (-3.722, d18, None),
        (-4.758, 0.12, 1.6691),
        (3.071, 0.18, None),  # 20
        (INF, 0.85, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5818646A/embodiment-4")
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
