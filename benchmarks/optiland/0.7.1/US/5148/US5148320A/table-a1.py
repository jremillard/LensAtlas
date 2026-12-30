"""Projection lens for a television tube, 83.9 mm, F/1.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.543  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 878.31  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.90945, -3.04102e-07, -3.17832e-10, 2.73442e-13, -6.7055e-17),
    4: (-2.1601, 1.54008e-07, -5.91317e-11, 2.4833e-13, -1.86228e-17),
    9: (6.19867, -3.06449e-08, 4.97526e-10, 1.87036e-13, 1.46377e-16),
    10: (-2.62756, 2.12633e-09, 1.10451e-10, 3.43109e-13, 1.71775e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (226.677, 6.682, 1.591617),  # 1
    (2045.943, 0.249, None),
    (84.498, 6.724, 1.49425),
    (153.369, 14.584, None),
    (334.907, 3.842, 1.624421),  # 5
    (110.254, 8.205, None),
    (80.508, 27.774, 1.591617),
    (-111.775, 17.664, None),
    (-144.905, 6.5, 1.49425),
    (-73.094, 26.889, None),  # 10
    (-41.819, 4.5, 1.624421),
    (-45.513, 7.1, 1.401958),
    (INF, 14.1, 1.5398),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5148320A/table-a1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
