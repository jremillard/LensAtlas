"""Zoom lens, 11 elements, 38.8 to 150.4 mm, f/4.6 to 11.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (1.35, 4.36, 14.4, 7.535511),
    2: (4.94, 4.41, 9.18, 22.442137),
    3: (13.07, 4.84, 2.09, 74.396957),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 1.09309e-05, 1.01988e-07, -8.56331e-10),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-21.121, 0.9, 1.84666),  # 1
        (-29.095, 0.12, None),
        (34.993, 2.6, 1.48749),
        (-34.993, d4, None),
        (-28.386, 1.0, 1.772499),  # 5
        (67.752, 0.89, None),
        (305.983, 1.7, 1.805181),
        (-25.451, 0.5, None),
        (INF, d9, None),
        (-12.495, 0.8, 1.834),  # 10
        (-21.729, 1.96, None),
        (-48.167, 2.46, 1.48749),
        (-17.117, 0.18, None),
        (50.923, 0.9, 1.84666),
        (21.439, 3.8, 1.583126),  # 15
        (-22.089, d16, None),
        (-39.736, 2.8, 1.84666),
        (-19.114, 0.51, None),
        (-20.723, 1.3, 1.772499),
        (1078.462, 3.86, None),  # 20
        (-19.439, 1.45, 1.772499),
        (-112.388, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661584B2/example-1")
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
