"""Camera lens, 10 elements, 60 mm, f/1.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -8.5225e-07, -5.676e-10, 1.4992e-13, -1.6259e-16),
    15: (0.0, -1.7723e-06, 8.2692e-11, 2.3793e-12, -8.3789e-16),
    17: (0.0, 6.8896e-06, -3.9892e-10, 9.329e-12, 9.1916e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.1841, 13.1942, 1.6968),  # 1
    (205.1956, 0.1, None),
    (59.2225, 6.699, 1.80518),
    (321.1775, 0.3, None),
    (235.9322, 2.5, 1.6668),  # 5
    (30.7841, 3.5294, None),
    (46.8064, 9.4561, 1.7725),
    (8767.7449, 3.607, 1.71736),
    (33.0015, 9.9244, None),
    (INF, 4.5111, None),  # 10
    (-58.6462, 2.2028, 1.6668),
    (40.4172, 10.3131, 1.7725),
    (-59.4413, 2.0283, None),
    (53.6221, 15.8144, 1.7725),
    (-103.9741, 3.2433, None),  # 15
    (-1219.5299, 20.5787, 1.7725),
    (-143.931, 4.1892, None),
    (-40.4277, 2.5, 1.6668),
    (550.9271, 7.00252, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-13")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
