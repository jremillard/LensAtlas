"""Zoom lens, 17 elements, 36.2 to 131 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d17, d23, d29, d31
    1: (39.258, 4.907, 10.682, 0.65, 38.083518),
    2: (17.095, 7.939, 6.011, 24.457, 38.08505),
    3: (0.65, 23.965, 0.5, 30.395, 38.072455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.0108e-07, -1.726e-09, 2.2527e-12, -1.9554e-15),
    10: (0.0, 8.0578e-07, 3.8063e-09, -1.2553e-11, 2.6607e-14),
    17: (0.0, 1.8796e-06, 1.6898e-09, -3.0787e-11, 9.7607e-14),
}  # fmt: skip


def rows(d9, d17, d23, d29, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (-223.0764, 1.85, 1.76182),  # 1
        (-93.5144, 0.12, None),
        (-116.7127, 0.85, 1.81554),
        (28.7056, 0.12, None),
        (27.6554, 4.85, 1.84666),  # 5
        (75.2765, 0.834, None),
        (94.268, 2.0, 1.48749),
        (-325.4895, 0.8, 1.6968),
        (37.8726, d9, None),
        (38.7791, 1.0, 1.85026),  # 10
        (19.8769, 6.2, 1.6968),
        (-74.0633, 0.55, 1.84666),
        (-358.8865, 0.12, None),
        (37.0599, 3.5, 1.497),
        (-226.1367, 0.12, None),  # 15
        (35.5491, 3.0, 1.497),
        (153.643, d17, None),
        (INF, 2.0, None),
        (341.9337, 1.91, 1.53358),
        (20.0111, 3.7582, None),  # 20
        (-20.8036, 0.65, 1.51821),
        (21.9088, 2.15, 1.72825),
        (-298.0561, d23, None),
        (-167.0599, 2.5, 1.53113),
        (-35.3445, 0.1, None),  # 25
        (-435.8022, 5.85, 1.48749),
        (-14.4781, 0.12, None),
        (-14.4036, 0.85, 1.834),
        (-28.0912, d29, None),
        (-250.4406, 2.2, 1.57135),  # 30
        (-132.5105, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5416639A/embodiment-8")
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
