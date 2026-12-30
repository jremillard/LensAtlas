"""Zoom lens, 11 elements, 28.2951 to 85.4017 mm, f/3.3 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15, d21
    1: (1.8837, 3.1101, 1.2558, 6.7027, 7.5972),
    2: (6.3575, 2.5346, 1.8314, 3.0018, 22.5827),
    3: (8.6717, 1.2558, 3.1101, 1.2558, 43.9649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-1.0, -0.0001413, 4.318e-08, -3.409e-08, 5.802e-10),
}  # fmt: skip


def rows(d4, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (37.7609, 1.256, 1.80518),  # 1
        (19.2931, 1.256, None),
        (15.9288, 5.022, 1.62041),
        (96.4898, d4, None),
        (-126.7035, 1.256, 1.713),  # 5
        (11.6539, 2.888, 1.80518),
        (40.0308, 1.507, None),
        (-22.6318, 1.256, 1.79668),
        (173.2295, d9, None),
        (24.6449, 1.758, 1.58913),  # 10
        (-25.219, d11, None),
        (INF, 1.884, None),
        (66.7317, 3.516, 1.5186),
        (-7.064, 1.507, 1.80518),
        (-10.3655, d15, None),  # 15
        (-25.1345, 2.637, 1.80518),
        (-13.6624, 0.126, None),
        (-21.2807, 1.256, 1.84042),
        (-77.5442, 4.096, None),
        (-9.4077, 1.507, 1.713),  # 20
        (-48.4592, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-28")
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
