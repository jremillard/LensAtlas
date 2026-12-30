"""Zoom projection lens for a digital chip, 21 to 41 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d17, d22
    1: (4160.6, 53.901, 2.0, 10.5),
    2: (6167.2, 20.228, 18.917, 10.5),
    3: (8173.2, 3.0, 35.978, 10.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.5042e-05, -4.6111e-08, 2.8946e-12, 1.5904e-13, -2.3985e-16, 1.1367e-19),
    2: (0.0, 2.7558e-05, -5.3311e-09, -2.9095e-10, 9.064e-13, -7.1726e-16, 1.7276e-19),
    17: (0.0, 2.201e-06, 9.262e-10, -1.0191e-13, 5.803e-16, -2.6548e-19, 5.8635e-22),
    18: (0.0, -7.1025e-07, -6.9015e-12, 1.3363e-12, -1.4732e-15, -2.1087e-18, 9.5727e-22),
}  # fmt: skip


def rows(d6, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (72.2998, 4.0, 1.49176),  # 1
        (24.4899, 27.09795, None),
        (-85.079, 3.0, 1.713),
        (55.3261, 0.5, None),
        (47.0661, 5.0, 1.80518),  # 5
        (201.3419, d6, None),
        (INF, 1.99828, None),
        (211.5049, 6.0, 1.56732),
        (-22.4657, 2.0, 1.63854),
        (-56.6906, 28.90509, None),  # 10
        (-29.6643, 2.0, 1.80518),
        (-374.7046, 7.0, 1.48749),
        (-42.3814, 0.5, None),
        (152.2023, 9.0, 1.58913),
        (-43.885, 0.5, None),  # 15
        (-258.2722, 6.0, 1.49176),
        (-72.151, d17, None),
        (-975.9416, 4.0, 1.49176),
        (-165.2441, 1.0, None),
        (INF, 70.67, 1.5168),  # 20
        (INF, 3.0, 1.50847),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417971B1/table-1")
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
