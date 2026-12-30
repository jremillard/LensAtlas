"""Zoom lens, 8 elements, 36.499 to 101.998 mm, f/2.86 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (28.163, 7.13908),
    2: (11.049, 17.39441),
    3: (0.8, 34.55877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.848904, -1.18325e-05, -2.24362e-07, 1.0183e-09, -1.61258e-11),
    15: (-0.740928, -1.15571e-05, 1.32849e-08, -1.08431e-10, 3.91805e-13),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-96.368, 0.8, 1.883),  # 1
        (29.333, 1.143, None),
        (31.271, 4.29, 1.80518),
        (215.479, d4, None),
        (17.287, 7.163, 1.497),  # 5
        (-49.128, 0.8, 1.7552),
        (-89.972, 3.383, None),
        (INF, 0.8, None),
        (26.13, 5.426, 1.49831),
        (-22.379, 0.8, 1.883),  # 10
        (85.054, 5.583, None),
        (INF, 14.0, None),
        (55.578, 2.742, 1.76182),
        (-1035.661, 7.107, None),
        (-12.689, 0.8, 1.497),  # 15
        (-94.418, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-17")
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
