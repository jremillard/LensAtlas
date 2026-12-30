"""Projection lens for a television tube, 84.2 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.822083, 9.6200438e-07, -2.2860192e-09, 7.5216228e-13, -7.5183611e-17),
    2: (4.3537569, -8.8163574e-07, -9.8732666e-10, 3.8056613e-13, -4.1792963e-17),
    3: (-56.912933, 1.4778507e-06, 2.1591005e-10, -4.7389959e-14, -1.5920805e-17),
    4: (-23.624878, 8.2483166e-07, -4.2019499e-11, 1.1675746e-13, -4.8150963e-17),
    8: (157.41711, 4.0271578e-07, 1.319058e-11, -1.4982471e-13, 4.1693026e-17),
    9: (-27.295013, 9.4030571e-07, 4.5176818e-10, -3.5836557e-13, 1.5429416e-16),
    10: (0.53007919, -3.4957948e-06, 3.5448675e-09, -2.3173867e-12, 7.137737e-16),
    13: (4.5813494, -2.3355796e-07, 1.18242e-10, -1.4486896e-14, 5.5873481e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (99.371, 8.874, 1.5889),  # 1
    (135.02, 18.997, None),
    (-271.78, 9.5, 1.49334),
    (-176.11, 0.5, None),
    (73.877, 30.0, 1.6228),  # 5
    (-78.0, 2.5, 1.79174),
    (-205.9, 13.3, None),
    (516.05, 7.2957, 1.49334),
    (-294.53, 30.113, None),
    (-51.543, 3.3421, 1.49334),  # 10
    (-50.132, 12.0, 1.44464),
    (INF, 13.4, 1.53983),
    (-341.28, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200814A/table-6a")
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
