"""Zoom lens, 8 elements, 36.504 to 102.032 mm, f/2.9 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (30.402, 7.83199),
    2: (11.879, 17.45254),
    3: (0.8, 33.53609),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.60175, -9.92714e-06, -8.10259e-08, 1.17072e-10, -2.49873e-12),
    16: (-0.709399, -2.29734e-05, -5.85055e-08, -1.52179e-09, 6.28546e-12),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-83.38, 0.8, 1.883),  # 1
        (33.027, 1.073, None),
        (34.906, 4.36, 1.78472),
        (647.228, d4, None),
        (19.178, 6.721, 1.5168),  # 5
        (-187.184, 1.664, None),
        (INF, 0.8, None),
        (30.373, 3.563, 1.51742),
        (-31.353, 0.1, None),
        (-32.321, 0.8, 1.84666),  # 10
        (152.357, 6.0, None),
        (INF, 11.287, None),
        (276.854, 7.042, 1.69895),
        (-11.945, 0.8, 1.883),
        (-86.726, 6.101, None),  # 15
        (-11.369, 0.8, 1.497),
        (-31.513, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-9")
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
