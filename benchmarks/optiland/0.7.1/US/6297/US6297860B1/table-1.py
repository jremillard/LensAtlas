"""Partly color corrected projection television lens, 77.3-77.8 mm, F/1.21-1.23, table 1. Optiland 0.7.1.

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
    1: (797.27, 26.426, 0.0),
    2: (946.72, 25.686, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.0861e-06, -4.6061e-10, -1.6847e-13, -7.9765e-17, 6.5207e-20, -8.3615e-24),
    2: (0.63398, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.70767, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -6.3055e-07, -7.9726e-10, -5.8507e-14, 1.6704e-17, 2.9988e-19, -1.5254e-22),
    8: (0.0, 4.4531e-07, -1.0971e-09, 4.4062e-12, -4.4536e-15, 2.2309e-18, -4.9618e-22),
    9: (0.0, 5.5645e-07, 3.3468e-09, -6.0536e-12, 9.1895e-15, -6.3376e-18, 1.6546e-21),
    10: (0.0, -5.7493e-06, 1.3479e-08, -3.1054e-11, 3.6189e-14, -2.0704e-17, 4.4979e-21),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (70.4152, 7.0, 1.59495),  # 1
        (61.499, 1.00352, None),
        (65.2526, 13.0, 1.49354),
        (144.1335, 12.8988, None),
        (75.8167, 20.0, 1.59142),  # 5
        (-105.1768, 0.2, None),
        (INF, 8.60337, None),
        (-125.8289, 10.0, 1.49354),
        (-95.7773, d9, None),
        (-44.4784, 4.0, 1.49354),  # 10
        (-44.0, 10.0, 1.423),
        (INF, 14.6, 1.563),
        (-350.0, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6297860B1/table-1")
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
