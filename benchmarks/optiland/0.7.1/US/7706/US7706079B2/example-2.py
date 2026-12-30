"""Zoom projection lens, 11 elements, 16.13 to 19.35 mm, f/1.58 to 1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.81  # no value depends on it

POSITIONS = {  # d5, d9, d12, d19, d23
    1: (10.02, 9.45, 17.63, 0.59, -0.1893397),
    2: (8.2, 0.69, 21.75, 7.05, -0.2761615),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 9.2611113e-05, -3.2210461e-05, 1.7526437e-06, -8.0129966e-08, -3.075548e-09, 1.0051556e-10, 1.0080899e-11, 9.7871354e-14, -3.733497e-14, -2.9733503e-15, -4.9902734e-17, 1.1190428e-17, 1.0479534e-18, -6.3763788e-20),
    13: (0.0, -5.5767565e-06, 0.00020242095, -4.2191169e-06, -8.9223906e-07, -5.4145676e-08, 1.3351071e-10, 1.9573862e-10, 3.9334383e-11, 3.5010492e-12, 3.5504609e-14, -3.5949533e-14, -6.3466711e-15, -3.9797372e-16, 9.2241979e-17),
    14: (0.0, 0.0, 0.00021988147, 0.0, -1.2949358e-06, -2.8892279e-08, 1.8084925e-09, 2.6348658e-10, 1.4594705e-11, 8.0948966e-14, -1.2338114e-13, -1.2909348e-14, -6.0826481e-16, 4.2713276e-17, 1.3409493e-17),
}  # fmt: skip


def rows(d5, d9, d12, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (52.786, 1.8, 1.8061),  # 1
        (21.683, 0.08, 1.52771),
        (18.725, 11.4, None),
        (-88.158, 1.6, 1.60311),
        (44.638, d5, None),  # 5
        (INF, 2.83, 1.84666),
        (-98.895, 0.2, None),
        (41.998, 3.59, 1.8061),
        (122.121, d9, None),
        (51.05, 5.03, 1.7725),  # 10
        (-67.926, 1.3, 1.84666),
        (-174.168, d12, None),
        (-35.017, 1.5, 1.80348),
        (-93.057, 3.4, None),
        (-19.601, 1.2, 1.84666),  # 15
        (76.886, 5.43, 1.60311),
        (-27.009, 0.2, None),
        (-345.777, 7.42, 1.6516),
        (-21.821, d19, None),
        (58.875, 5.76, 1.713),  # 20
        (-93.946, 7.4, None),
        (INF, 29.5, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7706079B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
