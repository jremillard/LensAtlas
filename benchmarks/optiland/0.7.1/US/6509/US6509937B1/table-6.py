"""US6509937B1: projection television lens, 74.891 mm, F/1.2, table 6. Optiland 0.7.1.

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
    1: (767.1, 25.585, 0.00066015),
    2: (911.38, 24.87, 0.00058743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.9013e-06, -1.9154e-09, -3.1595e-13, 3.095e-16, 2.521e-19, -1.0997e-22),
    2: (0.0, -8.7994e-07, -1.8549e-09, -4.8964e-14, 3.44e-16, 3.7063e-19, -2.0328e-22),
    4: (0.0, -2.7435e-08, 4.3221e-11, 1.1169e-14, -8.4e-18, 1.8572e-22, 1.4409e-23),
    8: (0.0, 3.5888e-07, -1.0615e-10, 3.6373e-12, -4.2898e-15, 2.5944e-18, -5.8481e-22),
    9: (0.0, 5.012e-07, 3.0579e-09, -4.8933e-12, 8.6057e-15, -6.9121e-18, 2.2734e-21),
    10: (0.0, -5.9421e-06, 1.2691e-08, -2.9059e-11, 3.5316e-14, -2.1902e-17, 5.2194e-21),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (66.0801, 9.0, 1.49378),  # 1
        (83.3993, 8.14818, None),
        (-136.9181, 9.0, 1.49378),
        (-158.808, 0.5, None),
        (82.2227, 20.0, 1.6413),  # 5
        (-123.0197, 15.47255, None),
        (INF, 0.1, None),
        (-481.6406, 10.0, 1.49378),
        (-106.7392, d9, None),
        (-48.7618, 4.0, 1.49378),  # 10
        (-45.0, 11.5, 1.4474),
        (INF, 14.6, 1.56301),
        (-350.0, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6509937B1/table-6")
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
