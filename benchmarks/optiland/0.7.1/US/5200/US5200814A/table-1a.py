"""Projection lens for a television tube, 86.24 mm, F/0.93. Optiland 0.7.1.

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
    1: (-22.091248, 7.1452882e-07, -1.625114e-09, 4.8222738e-13, -4.2599762e-17),
    2: (2.1841469, -1.3045701e-06, 4.1991921e-10, -1.8164626e-13, 3.6866791e-17),
    3: (11.628045, 2.2424447e-06, 7.12626e-10, -2.9057843e-13, 3.4258433e-17),
    4: (7.8451805, 1.8531955e-06, 9.786584e-11, -9.7439316e-15, -7.0563651e-18),
    8: (198426.56, -9.8303516e-09, -3.2923198e-10, 2.0638499e-13, -1.8752912e-17),
    9: (10.558845, 8.3145824e-07, 3.0054714e-10, -1.7884294e-13, 1.7736483e-16),
    10: (-0.93910939, -3.6342744e-06, 1.6067425e-09, -1.0267507e-12, 1.7319606e-16),
    13: (4.5813494, -2.3355796e-07, 1.18242e-10, -1.4486896e-14, 5.5873481e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (97.999, 8.874, 1.49334),  # 1
    (188.61, 19.0, None),
    (-189.8, 9.2, 1.49334),
    (-160.57, 0.8223, None),
    (73.028, 31.0, 1.6228),  # 5
    (-100.0, 2.4, 1.79174),
    (-298.27, 12.2, None),
    (18188.0, 9.1432, 1.49334),
    (-198.57, 30.906, None),
    (-52.6, 3.4048, 1.49334),  # 10
    (-50.774, 12.0, 1.44464),
    (INF, 13.4, 1.53983),
    (-341.28, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200814A/table-1a")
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
