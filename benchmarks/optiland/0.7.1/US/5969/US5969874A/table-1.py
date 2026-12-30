"""Long projection lens for a liquid crystal or mirror panel, 515 mm, F/5.28, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d8, d9
    1: (17820.4, 84.377, -69.197, 340.005),
    2: (5803.75, 87.132, -33.674, 340.005),
    3: (10954.5, 85.161, -58.998, 340.005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.1941e-08, 1.1394e-12, -9.4992e-16, -5.696e-20, 1.1729e-24, -5.2932e-28),
    2: (0.0, -1.1391e-07, 1.33e-11, -3.3639e-15, 4.442e-19, -3.2536e-23, 1.2845e-27),
    4: (0.0, 5.6668e-08, -5.2761e-12, 3.704e-16, -5.8822e-20, -7.7815e-24, 2.6646e-28),
}  # fmt: skip


def rows(d4, d8, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (145.6603, 20.0, 1.49354),  # 1
        (771.1563, 8.16629, None),
        (-343.2301, 10.0, 1.59495),
        (529.631, d4, None),
        (243.9732, 20.0, 1.51872),  # 5
        (-243.9732, 97.41089, None),
        (-105.3823, 5.5, 1.59142),
        (-366.2086, d8, None),
        (INF, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969874A/table-1")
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
