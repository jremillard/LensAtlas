"""US6791629B2: projection television lens, 82.274 mm, F/1.39, table 5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d12
    1: (860.41, 31.252, 0.0),
    2: (725.13, 32.345, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.5164e-06, -3.1781e-09, 6.8174e-13, 9.0785e-16, -4.9563e-19, 6.5479e-23),
    2: (0.0, -2.0075e-06, -3.2893e-09, 1.1892e-12, 6.6158e-16, -3.887e-19, 3.708e-23),
    7: (0.0, -9.7221e-07, -6.3343e-10, 1.9162e-12, -2.8194e-15, 1.9415e-18, -5.9326e-22),
    8: (0.0, 1.2956e-07, 9.0572e-10, -2.6712e-12, 4.3006e-15, -2.8414e-18, 6.1162e-22),
    9: (0.0, -1.8419e-06, 1.3281e-08, -2.42e-11, 2.421e-14, -1.225e-17, 2.5283e-21),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (51.8175, 5.0, 1.49377),  # 1
        (51.3029, 23.0439, None),
        (INF, 4.0, None),
        (73.8, 18.0, 1.59141),
        (-149.6273, 12.0, None),  # 5
        (INF, 13.27802, None),
        (-595.364, 6.5, 1.49377),
        (-98.1725, d8, None),
        (-41.0654, 4.0, 1.49377),
        (-50.0, 9.0, 1.435),  # 10
        (INF, 14.1, 1.56199),
        (-350.0, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791629B2/table-5")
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
