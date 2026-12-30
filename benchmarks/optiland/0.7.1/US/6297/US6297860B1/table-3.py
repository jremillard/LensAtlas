"""Partly color corrected projection television lens, 74.9-75.4 mm, F/1.19-1.2, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (771.31, 25.827, -0.004),
    2: (916.02, 25.115, -0.004),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.6137e-06, -9.3026e-10, -4.237e-13, 6.9489e-17, 1.8182e-19, -5.1822e-23),
    3: (0.0, -9.0208e-07, -1.4302e-09, -3.1208e-16, 1.4607e-16, 2.6774e-19, -1.1444e-22),
    8: (0.0, 5.8996e-08, -7.7972e-10, 3.5734e-12, -4.0936e-15, 2.7666e-18, -6.688e-22),
    9: (0.0, -3.9337e-08, 2.5609e-09, -5.1742e-12, 8.6565e-15, -6.7957e-18, 2.2546e-21),
    10: (0.0, -6.4458e-06, 1.3223e-08, -2.9071e-11, 3.5175e-14, -2.2029e-17, 5.3207e-21),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (68.158, 5.0, 1.59495),  # 1
        (60.0, 10.0, 1.49354),
        (85.39, 4.77696, None),
        (INF, 5.0, None),
        (87.6719, 20.0, 1.64128),  # 5
        (-111.6353, 12.84178, None),
        (INF, 0.1, None),
        (-353.2924, 10.0, 1.49354),
        (-90.3933, d9, None),
        (-45.984, 4.0, 1.49354),  # 10
        (-45.0, 11.5, 1.4474),
        (INF, 14.6, 1.563),
        (-350.0, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6297860B1/table-3")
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
print(json.dumps(out))
