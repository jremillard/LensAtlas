"""US6791629B2: projection television lens, 77.536 mm, F/1.23, table 2. Optiland 0.7.1.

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
    1: (818.2, 30.819, -0.00040704),
    2: (712.57, 31.589, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.2265e-06, -2.3882e-09, -6.4006e-13, 1.4984e-15, -5.8274e-19, 6.8878e-23),
    2: (0.0, -3.6048e-07, -2.7724e-09, 1.5192e-13, 1.1811e-15, -5.1374e-19, 7.0884e-23),
    7: (0.0, -7.3999e-07, -4.0344e-10, 2.7663e-12, -3.5022e-15, 4.4633e-18, -2.1176e-21),
    8: (0.0, 7.229e-07, -6.1251e-11, -1.3445e-14, 3.3606e-15, -1.8271e-18, 3.2661e-23),
    9: (0.0, -4.7004e-06, 1.7256e-08, -3.4844e-11, 3.7322e-14, -1.98e-17, 3.8942e-21),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (53.774, 5.0, 1.49378),  # 1
        (56.183, 27.79806, None),
        (INF, -1.0, None),
        (66.5924, 21.0, 1.59142),
        (-171.5276, 13.30545, None),  # 5
        (INF, 4.17071, None),
        (-400.0, 6.0, 1.49378),
        (-87.9944, d8, None),
        (-43.0597, 4.0, 1.49378),
        (-45.0, 9.0, 1.4374),  # 10
        (INF, 14.1, 1.56301),
        (-350.0, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791629B2/table-2")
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
