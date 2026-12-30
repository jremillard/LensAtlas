"""Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-74.16547, 3.579802e-05, -8.620212e-08, 1.261877e-10, -6.618258e-14, -1.028724e-17, 2.355187e-20),
    2: (-34.29799, 3.838772e-05, -1.30604e-07, 2.414667e-10, -1.70069e-13, -2.008478e-18, 3.566405e-20),
    17: (-60.25486, 5.558487e-06, -1.878464e-07, -3.556067e-10, 2.650949e-12, -7.783328e-15, 1.282689e-17),
    18: (1.516725, 7.666106e-06, -8.713579e-08, -6.730022e-10, 3.496107e-12, -8.021339e-15, 9.377634e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-983.365, 4.0, 1.491),  # 1
    (653.741, 0.2499424, None),
    (36.94893, 2.1, 1.834807),
    (19.97813, 11.22461, None),
    (-475.8158, 7.07271, 1.651597),  # 5
    (38.10695, 12.69479, None),
    (303.8669, 17.00057, 1.834807),
    (20125.23, 15.03549, None),
    (29.67926, 3.0, 1.846659),
    (103.5221, 4.459065, None),  # 10
    (INF, 16.34328, None),
    (-22.87292, 1.499737, 1.84666),
    (22.57837, 5.2, 1.816),
    (-60.01505, 2.294606, None),
    (37.30937, 8.0, 1.788),  # 15
    (-54.73622, 0.2497811, None),
    (68.30609, 2.5, 1.491),
    (-124.9488, 4.937, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.74, 1.471693),
    (INF, 1.562915, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-3")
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
