"""Infrared lens, 4 elements, 2.855 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-6.8246, 0.15482, -0.18487, 0.10262, -0.19769, 0.21613, -0.29139),
    4: (-170.55, -0.039271, -0.15927, 0.099281, -0.48807, 0.62845, -0.30062),
    5: (1.6461, -0.043192, -0.71753, 0.95669, -0.26996, 0.90112, -0.90112),
    6: (-0.61148, 0.62907, -1.8318, 2.1348, -1.3225, 0.90233, -0.36907),
    7: (-13.664, 0.66619, -1.5174, 1.8743, -1.9775, 1.4197, -0.43269),
    8: (-19.942, -0.15415, 0.28817, -0.32499, 0.082781, 0.056011, -0.025032),
    9: (-0.94687, -0.36471, 0.19169, -0.10469, 0.041125, -0.008531, 0.000682),
    10: (-0.80878, -0.3223, 0.12387, -0.042475, 0.008668, -0.00084, 1.2e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.121, None),  # 1
    (INF, -0.121, None),
    (1.696, 0.462, 1.633),
    (7.599, 0.512, None),
    (-2.1, 0.313, 1.633),  # 5
    (-2.103, 0.201, None),
    (-1.212, 0.515, 1.633),
    (-1.728, 0.117, None),
    (0.972, 0.572, 1.633),
    (1.011, 0.704, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.365, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10209495B2/embodiment-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
