"""Wide-angle lens with four plastic elements, 2.24 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000204008, 6.2491e-07, -4.38395e-08, 1.16815e-09),
    2: (0.0, 0.000222072, -8.68853e-06, -2.17717e-08, -3.2636e-10),
    3: (0.0, -0.000387078, 1.20468e-06, -4.04703e-08, 1.17481e-09),
    4: (0.0, 0.000166014, -8.62906e-06, -2.17528e-08, -3.26363e-10),
    5: (0.0, -0.00190004, -1.87519e-05, -4.40205e-08, -3.51066e-10),
    6: (0.0, 0.000963231, 2.93183e-05, 2.60976e-08, -3.92873e-10),
    7: (0.0, -0.00161728, -1.87977e-05, -4.40311e-08, -3.51069e-10),
    8: (0.0, 0.00112627, 2.91085e-05, 2.59785e-08, -3.92916e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (34.549, 1.6, 1.49018),  # 1
    (3.723, 1.87, None),
    (30.581, 1.6, 1.49018),
    (3.299, 3.91, None),
    (9.048, 2.62, 1.49018),  # 5
    (-4.873, 0.5, None),
    (17.769, 2.62, 1.49018),
    (-4.484, 0.0, None),
    (INF, 4.53, 1.51633),
    (INF, 2.265347, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5680259A/embodiment-1")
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
