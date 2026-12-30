"""Projection television lens with 6 lenses, two of them plastic, for a curved tube, embodiment 3. Optiland 0.7.1.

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
DISTANCE = 661.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.680527, -1.16315e-07, -1.92646e-09, 9.21496e-13, -8.83314e-17),
    4: (-1.02223, 5.45047e-07, -1.06847e-09, 4.63669e-13, 2.39412e-16),
    9: (9.005174, -6.23183e-07, 1.65962e-09, 2.53944e-12, -1.30949e-15),
    10: (-3.355078, -1.03191e-07, 9.93971e-10, 2.9658e-12, -7.70701e-16),
    11: (0.347999, -3.76926e-06, 7.05343e-09, -8.01936e-12, 3.77622e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (267.13, 5.54, 1.62443),  # 1
    (156.51, 0.18, None),
    (60.37, 6.0, 1.49425),
    (89.41, 19.11, None),
    (58.22, 11.61, 1.59161),  # 5
    (404.13, 6.62, None),
    (218.16, 8.3, 1.59161),
    (-157.64, 9.71, None),
    (-127.2, 6.0, 1.49425),
    (-68.62, 25.96, None),  # 10
    (-39.55, 3.77, 1.62443),
    (-43.54, 7.1, 1.42601),
    (INF, 14.1, 1.5398),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572364A/table-1-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
