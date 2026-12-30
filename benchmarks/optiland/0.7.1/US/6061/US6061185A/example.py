"""Projection television lens, 6 lenses, for magnifications of 13 to 58. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d8, d10
    1: (1996.8, 53.472, 21.564, 48.495),
    2: (3351.5, 52.019, 22.546, 44.028),
    3: (8479.6, 50.363, 23.668, 39.444),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.71519e-07, -1.066398e-10, -1.086259e-14, 2.872017e-18),
    2: (0.0, -1.819931e-07, -1.265557e-10, 3.076731e-16, 1.973677e-18),
    9: (0.0, -7.606231e-07, -4.117777e-10, -3.939333e-14, 4.065615e-17),
    10: (0.0, -2.399303e-07, -5.268678e-10, 6.518539e-14, 1.403711e-17),
    11: (0.0, 4.958181e-07, 1.829423e-11, -4.928216e-14, 1.073369e-17),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (116.5818, 10.0, 1.491),  # 1
        (149.146, d2, None),
        (117.7128, 28.72193, 1.5891),
        (-327.9473, 1.00422, None),
        (-1952.6521, 6.50411, 1.8052),  # 5
        (133.5159, 6.73983, None),
        (87.2099, 29.87162, 1.5891),
        (-1095.439, d8, None),
        (133.4135, 10.0, 1.491),
        (130.0155, d10, None),  # 10
        (-55.1509, 4.0, 1.5067),
        (-66.47, 8.0, 1.4383),
        (INF, 10.3, 1.5688),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6061185A/example")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
