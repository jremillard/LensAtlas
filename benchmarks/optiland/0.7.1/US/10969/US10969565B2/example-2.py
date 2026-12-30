"""Dot projector lens, 4 lenses, 4.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.7619, 0.80505, -4.6397, 22.41, -57.501, 60.022, 13.993, -56.479),
    2: (32.9459, 0.40667, -5.2418, 43.291, -244.89, 766.53, -1237.5, 807.25),
    3: (2.2313, -0.06241, -35.615, 851.55, -12697.0, 100810.0, -367190.0, 491090.0),
    4: (3.166, 0.56913, -24.765, 903.22, -19548.0, 230170.0, -1386900.0, 3400800.0),
    5: (-1.4757, -0.11151, 3.6489, -67.726, 675.78, -3545.8, 9259.8, -9255.9),
    6: (-0.2478, -0.13269, 5.7543, -73.179, 414.21, -1176.9, 1581.1, -754.35),
    7: (3.5218, -0.02358, 2.2522, -27.978, 148.27, -393.51, 509.08, -253.4),
    8: (0.1311, 0.013259, -0.1876, 1.5473, -6.4581, 14.063, -15.225, 6.4491),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8636, 0.5569, 1.63),  # 1
    (7.4739, 0.5059, None),
    (-0.8767, 0.22, 1.63),
    (0.9064, 0.5288, None),
    (-0.9557, 0.3593, 1.53),  # 5
    (-0.8464, 0.03, None),
    (-1.822, 0.6193, 1.75),
    (-1.1131, -0.2412, None),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10969565B2/example-2")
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
