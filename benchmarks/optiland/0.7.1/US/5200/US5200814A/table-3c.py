"""Projection lens for a television tube, 82.18 mm. Optiland 0.7.1.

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
    1: (-16.197183, 1.149117e-06, -2.4727174e-09, 8.1388013e-13, -8.0439262e-17),
    2: (5.1115932, -8.8967122e-07, -8.8755521e-10, 4.2184259e-13, -6.7878695e-17),
    3: (34.294391, 1.2839024e-06, 5.5437765e-10, -1.2751304e-13, -4.582225e-18),
    4: (-1.2040746, 5.7451963e-07, -9.2368711e-11, 1.411976e-13, -3.8408993e-17),
    8: (-124.71466, 1.4982927e-06, -2.4047198e-10, 1.0682642e-12, -6.6120374e-16),
    9: (-34.169188, 2.1471051e-06, -1.3431777e-11, 1.2647815e-12, -6.7387725e-16),
    10: (0.44327094, -2.1713278e-06, 1.999473e-09, -1.4895256e-12, 6.0904636e-16),
    13: (4.5813494, -2.3355796e-07, 1.18242e-10, -1.4486896e-14, 5.5873481e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (90.538, 8.874, 1.5889),  # 1
    (132.56, 18.89, None),
    (-395.96, 9.5, 1.49334),
    (-121.26, 0.5, None),
    (80.34, 27.0, 1.6228),  # 5
    (-75.0, 1.5, 1.62399),
    (-7000.0, 12.692, None),
    (409.26, 7.2957, 1.49334),
    (-305.62, 27.911, None),
    (-52.317, 3.3421, 1.49334),  # 10
    (-50.132, 12.0, 1.44464),
    (INF, 13.4, 1.53983),
    (-341.28, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200814A/table-3c")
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
