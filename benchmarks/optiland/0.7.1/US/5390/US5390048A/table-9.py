"""Projection lens, 10 elements, 60.509 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-40.5946, -4.74285e-07, 1.89496e-10, 2.09117e-13, 1.00847e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (112.754, 3.0, 1.59143),  # 1
    (60.466, 10.0, None),
    (114.559, 10.5, 1.62408),
    (-269.553, 0.2, None),
    (111.591, 3.0, 1.66152),  # 5
    (35.325, 28.54, None),
    (4306.29, 13.4, 1.62408),
    (-27.17, 12.45, 1.6966),
    (173.195, 62.87, None),
    (-194.62, 2.0, 1.79192),  # 10
    (183.071, 8.5, 1.51825),
    (-83.796, 0.3, None),
    (-509.902, 6.7, 1.51825),
    (-97.465, 0.2, None),
    (252.748, 8.5, 1.51825),  # 15
    (-113.928, 169.15, None),
    (INF, 8.0, 1.49383),
    (-87.188, 8.445849, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/table-9")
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
