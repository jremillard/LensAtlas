"""Camera lens, 6 elements, 22.99 mm, f/2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (INF, 11.29),
    2: (469.55, 12.129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.48729e-05, -3.64206e-07, 9.41909e-09, -2.27481e-10),
    10: (0.0, 5.05271e-05, 3.24752e-07, -1.48743e-09, 3.86782e-11),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-19.042, 1.0, 1.68893),  # 1
        (32.587, 0.1, None),
        (17.848, 2.33, 1.883),
        (-21.421, 0.8, None),
        (INF, 4.39, None),  # 5
        (-8.787, 0.8, 1.68893),
        (24.308, 3.01, 1.83481),
        (-19.079, 0.1, None),
        (-59.475, 2.36, 1.77387),
        (-14.339, d10, None),  # 10
        (-13.524, 1.2, 1.6727),
        (-22.904, 5.619, None),
        (INF, 1.3, 1.5168),
        (INF, 0.500035, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9201223B2/embodiment-2")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
