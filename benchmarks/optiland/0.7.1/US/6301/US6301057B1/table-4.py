"""Long projection lens for a liquid crystal or mirror panel, 582 mm, F/4.5-4.6, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d11, d12
    1: (29701.2, 78.21, 98.959, -160.0, 503.994),
    2: (5890.56, 79.754, 98.959, -108.039, 503.862),
    3: (8914.33, 79.42, 98.959, -131.082, 504.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.5, 9.3495e-09, -7.0233e-12, -6.52e-16, 5.8269e-21, -1.2053e-24, 3.0711e-28),
    2: (0.0, 4.8705e-08, -8.3045e-12, -7.3948e-16, -7.2417e-20, 1.232e-23, -9.8789e-29),
}  # fmt: skip


def rows(d2, d6, d11, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (152.0189, 23.9, 1.49354),  # 1
        (144.8473, d2, None),
        (-3900.0001, 12.0, 1.76866),
        (323.5706, 17.50377, None),
        (374.5398, 31.0, 1.64129),  # 5
        (-184.956, d6, None),
        (-266.9933, 12.5, 1.64129),
        (-198.9568, 12.51129, None),
        (INF, 30.0, None),
        (-184.7593, 9.0, 1.48914),  # 10
        (3900.0001, d11, None),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6301057B1/table-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
