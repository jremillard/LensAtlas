"""Long projection lens for a liquid crystal or mirror panel, 555-619 mm, F/4.5-5, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d10, d11
    1: (29718.4, 93.6, 90.628, -160.0, 503.973),
    2: (5903.86, 95.1, 90.628, -108.143, 503.989),
    3: (8928.25, 94.53, 90.628, -131.193, 503.986),
    4: (8950.51, 94.53, 74.5, -74.62, 504.004),
    5: (8960.51, 94.53, 103.89, -172.691, 503.963),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.5, 5.4286e-08, 2.0878e-12, -6.0772e-16, 2.857e-19, -4.794e-23, 2.9585e-27),
}  # fmt: skip


def rows(d2, d6, d10, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (1634.374, 20.0, 1.49354),  # 1
        (1106.59, d2, None),
        (6000.0001, 12.0, 1.76866),
        (301.7851, 11.37822, None),
        (322.8628, 33.6, 1.64129),  # 5
        (-195.198, d6, None),
        (-263.7858, 13.0, 1.64129),
        (-194.8775, 54.52309, None),
        (-159.2364, 9.0, 1.48914),
        (3900.0001, d10, None),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6301057B1/table-1")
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
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
print(json.dumps(out))
