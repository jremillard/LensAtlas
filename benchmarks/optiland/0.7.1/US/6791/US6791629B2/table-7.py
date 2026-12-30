"""US6791629B2: projection television lens, 76.649 mm, F/1.24, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (764.01, 22.008, -0.00043139),
    2: (824.34, 21.625, -0.00045355),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.144e-07, -1.751e-09, -1.8974e-12, 2.2461e-15, -7.9927e-19, 9.4647e-23),
    2: (0.0, 3.8379e-07, -3.1875e-09, 2.7201e-13, 9.8151e-16, -3.8636e-19, 4.0804e-23),
    8: (0.0, -2.3042e-06, 1.3927e-09, -6.3058e-12, 4.6078e-15, -2.3532e-18, -1.3804e-21),
    9: (0.0, -2.0737e-07, -3.7147e-09, 3.3365e-12, -4.813e-15, 2.4878e-18, -1.6154e-21),
    10: (0.0, -2.9061e-06, 1.299e-08, -3.2841e-11, 4.4971e-14, -3.1733e-17, 8.8946e-21),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (54.5799, 5.0, 1.49378),  # 1
        (58.6349, 23.95383, None),
        (INF, -5.0, None),
        (62.5, 30.0, 1.5914),
        (-62.5, 6.0, 1.7231),  # 5
        (-109.4412, 7.91182, None),
        (INF, 9.0, None),
        (1249.709, 7.3, 1.49378),
        (-155.2043, d9, None),
        (-36.3132, 4.0, 1.49378),  # 10
        (-40.0, 9.0, 1.4374),
        (INF, 14.1, 1.56301),
        (-350.0, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791629B2/table-7")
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
