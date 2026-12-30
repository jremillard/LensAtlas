"""Projection lens for a television tube, 82.08 mm. Optiland 0.7.1.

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
    1: (-14.252677, 8.9568914e-07, -2.1814219e-09, 7.789129e-13, -9.2050459e-17),
    2: (5.9230633, -7.8229976e-07, -8.013934e-10, 5.5336996e-13, -1.288945e-16),
    3: (-18.355804, 7.0309511e-07, 4.1546167e-10, 2.8583947e-14, -1.0394242e-16),
    4: (-17.095596, 2.6480564e-07, -3.5712502e-11, 6.2280096e-14, -5.2936423e-17),
    7: (768.32666, -1.7966119e-07, 3.8129366e-10, 9.3625872e-15, 1.6871918e-16),
    8: (-21.525909, -3.2374192e-07, 7.2176332e-10, -1.1933054e-13, 2.5380283e-16),
    9: (0.53007919, -3.4957948e-06, 3.5448675e-09, -2.3173867e-12, 7.137737e-16),
    12: (4.5813494, -2.3355796e-07, 1.18242e-10, -1.4486896e-14, 5.5873481e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (92.496, 8.2061, 1.5889),  # 1
    (140.26, 12.697, None),
    (-407.37, 11.749, 1.49334),
    (-322.9, 0.5, None),
    (95.176, 21.675, 1.6228),  # 5
    (-172.61, 21.843, None),
    (1127.8, 7.2957, 1.49334),
    (-151.78, 27.984, None),
    (-51.543, 3.3421, 1.49334),
    (-50.132, 12.0, 1.44464),  # 10
    (INF, 13.4, 1.53983),
    (-341.28, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200814A/table-7a")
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
