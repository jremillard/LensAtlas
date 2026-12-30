"""Camera lens, 5 elements, 17.9628 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.776, -0.0006638, -1.364e-05, -1.37e-07, 1.889e-09, -2.214e-10),
    2: (0.183, -0.0008548, -2.273e-05, -2.557e-07, -1.674e-09, -3.297e-10),
    9: (41.137, -0.0004531, -3.009e-05, 3.328e-06, -2.299e-07, 5.24e-09),
    10: (-10.0, -0.0007443, 7.032e-07, -1.73e-07, 1.228e-09, 7.741e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.7958, 2.2704, 1.53),  # 1
    (5.9116, 1.7467, None),
    (INF, 4.701, None),
    (38.4573, 4.3977, 1.62),
    (-13.2139, 0.0913, None),  # 5
    (9.2253, 3.6322, 1.59),
    (-33.7254, 3.5594, 1.74),
    (6.5423, 2.3009, None),
    (84.2092, 5.0193, 1.69),
    (-99.0279, 0.5847, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 2.3916, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-15")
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
