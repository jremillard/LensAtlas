"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (14.397, 51.037334),
    2: (7.753, 64.061113),
    3: (3.23, 80.808303),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -2.4751e-05, 7.16e-09, -8.4637e-10),
    5: (0.0, -6.3349e-05, -3.2364e-07, -1.1035e-08),
    6: (0.0, -6.7323e-05, -7.6224e-07, -1.8025e-09),
    7: (0.0, 7.4134e-05, -8.0597e-07, 9.495e-09),
    8: (0.0, 0.00013887, -2.1954e-07, 5.5614e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (79.193, 1.2, 1.67),  # 1
        (12.302, 6.2, None),
        (28.408, 3.8, 1.834),
        (43.479, d4, None),
        (19.096, 5.5, 1.5817),  # 5
        (-43.042, 4.5, None),
        (-1174.453, 3.5, 1.8335),
        (78.899, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-2")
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
