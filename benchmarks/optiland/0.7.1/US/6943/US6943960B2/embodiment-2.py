"""Zoom lens, 6 elements, 5.81 to 15.98 mm, f/2.9 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (14.59, 5.38, 0.009159182),
    2: (7.24, 9.48, 0.01355219),
    3: (2.83, 16.26, 0.01095789),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-6.0453318, 0.0029793278, -0.00027004844, -1.5257602e-05, -1.7165122e-07),
    10: (-0.9971455, 0.0033602408, 1.0036066e-05, -1.7692234e-05, -1.3898743e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (407.8429, 1.0, 1.80348),  # 1
        (5.7054, 2.19, None),
        (8.2507, 1.81, 1.92286),
        (13.8073, d4, None),
        (INF, 0.4, None),  # 5
        (5.4784, 3.57, 1.713),
        (-5.4784, 0.56, 1.6668),
        (7.1924, 0.15, None),
        (6.0289, 1.05, 1.50869),
        (8.1296, d10, None),  # 10
        (19.8035, 1.77, 1.48749),
        (-34.6993, 3.92, None),
        (INF, 0.91, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943960B2/embodiment-2")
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
