"""Projection television lens, 85 mm, NA 0.385, four aspheric surfaces. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -1.09378e-06, 5.38097e-10, -8.52732e-13, 3.51637e-16, -7.05982e-20),
    3: (-1.0, -2.89795e-07, 5.86785e-10, -5.2329e-13, 2.18841e-16, -3.30159e-20),
    7: (-1.0, -8.48738e-08, -4.0703e-11, -1.34318e-14, 3.54263e-18, 2.84704e-21),
    8: (-1.0, -2.90482e-06, 3.57137e-10, 1.72751e-13, -3.19063e-16, 6.10782e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (91.163852, 10.0, 1.49),  # 1
    (112.448, 21.9, None),
    (109.89615, 0.04, 1.57),
    (113.9212, 33.0, 1.592),
    (-51.28205, 3.4, 1.625),  # 5
    (-77.93017, 0.17, 1.57),
    (-74.272905, 60.14, None),
    (-41.782264, 3.0, 1.49),
    (INF, 2.420254, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5016994A/figure-3")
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
