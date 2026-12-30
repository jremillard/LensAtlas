"""Projection lens for a television tube, 84.1 mm, F/1.12. Optiland 0.7.1.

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
DISTANCE = 881.53  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.953394, -3.82026e-07, -1.48962e-10, 7.5579e-14, -5.77405e-17),
    4: (8.901923, 1.04536e-07, 2.61994e-11, 1.05877e-13, -5.11341e-17),
    9: (-0.858181, -8.3166e-07, 6.86964e-10, -1.08258e-12, 3.06723e-16),
    10: (-0.800814, 2.07232e-07, -3.67751e-10, -1.45231e-13, -8.9124e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (88.613, 9.33, 1.591617),  # 1
    (219.104, 3.318, None),
    (100.907, 6.724, 1.49425),
    (175.93, 10.086, None),
    (323.343, 3.824, 1.624421),  # 5
    (87.142, 8.941, None),
    (79.708, 23.436, 1.591617),
    (-102.167, 21.583, None),
    (-126.946, 6.76, 1.49425),
    (-66.939, 22.366, None),  # 10
    (-40.95, 4.5, 1.624428),
    (-44.812, 6.9, 1.401958),
    (INF, 14.1, 1.5398),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5148320A/table-a2")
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
