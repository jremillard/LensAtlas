"""US6509937B1: projection television lens, 76.723 mm, F/1.18, table 4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d10, d14
    1: (790.87, 25.191, -0.00021628),
    2: (941.19, 24.361, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.1988e-06, -5.846e-10, -4.2792e-13, 8.3067e-17, 1.4019e-19, -4.0002e-23),
    2: (2.535, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 2.0254e-06, 5.0741e-10, -1.9433e-13, 2.6647e-17, 5.0827e-20, -6.2367e-23),
    4: (0.0, 1.2451e-06, -4.8854e-10, -1.5756e-13, 1.0043e-16, 1.0073e-19, -7.879e-23),
    9: (0.0, 4.8154e-08, -1.5852e-09, 4.3827e-12, -4.4697e-15, 2.092e-18, -4.0078e-22),
    10: (0.0, 2.0855e-07, 3.9434e-09, -7.0469e-12, 8.8524e-15, -5.322e-18, 1.35e-21),
    11: (0.0, -4.5889e-06, 1.6253e-08, -3.1557e-11, 3.6166e-14, -2.2102e-17, 5.6074e-21),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (72.3377, 9.0, 1.49378),  # 1
        (91.114, 10.41842, None),
        (-406.6947, 9.0, 1.49378),
        (-618.5699, 9.53, None),
        (INF, -8.97812, None),  # 5
        (69.7589, 23.0, 1.64129),
        (-188.9344, 9.58138, None),
        (INF, 5.79474, None),
        (-3588.2802, 12.0, 1.49378),
        (-111.8675, d10, None),  # 10
        (-40.042, 4.0, 1.49378),
        (-45.0, 9.0, 1.432),
        (INF, 14.1, 1.56199),
        (-350.0, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6509937B1/table-4")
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
