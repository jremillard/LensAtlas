"""Zoom lens, 13 elements, 36 to 102 mm, f/3.6 to 4.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d26
    1: (-4.9, 14.488, 4.7, 36.76622),
    2: (5.498, 6.683, 2.107, 47.0283),
    3: (12.043, 1.36, 0.886, 53.44756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (0.0, -6.5989e-05, -6.4604e-08, -6.4909e-09, 1.1842e-10, -8.316e-13),
}  # fmt: skip


def rows(d6, d14, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (115.469, 2.1, 1.84666),  # 1
        (44.489, 7.35, 1.67),
        (-343.699, 0.1, None),
        (29.399, 3.25, 1.6968),
        (50.429, 5.75, None),  # 5
        (INF, d6, None),
        (67.068, 1.15, 1.7725),
        (14.318, 3.95, None),
        (-684.36, 1.1, 1.67),
        (36.228, 0.28, None),  # 10
        (19.738, 2.6, 1.84666),
        (111.064, 1.62, None),
        (-29.167, 1.1, 1.58913),
        (70.766, d14, None),
        (INF, 1.0, None),  # 15
        (24.604, 3.15, 1.67),
        (-71.587, 0.15, None),
        (36.391, 6.0, 1.5168),
        (-15.033, 2.5, 1.80741),
        (91.766, d20, None),  # 20
        (59.139, 3.0, 1.72),
        (-22.069, 0.4, None),
        (INF, 3.21, None),
        (-25.829, 0.035, 1.5179),
        (-22.819, 1.8, 1.805),  # 25
        (438.4, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5870230A/embodiment-2")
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
