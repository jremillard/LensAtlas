"""Endoscope objective, 8 elements, 0.702 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.035  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.0716898, -0.0689122, 0.00574472, 0.0204598),
    6: (-0.130259, 0.0531045, -0.0689122, 0.0212911, -0.00279626),
    18: (0.0, -0.00409946, 0.0610747, -0.0368003, 0.00079625),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.335196, 1.883),  # 1
    (1.00847, 0.469274, None),
    (1.73184, 0.470085, 1.9591),
    (2.91464, 0.351955, None),
    (-11.88457, 1.005587, 1.5163),  # 5
    (1.82961, 0.52514, None),
    (-1.64469, 0.883901, 1.816),
    (-1.81306, 0.111732, None),
    (INF, 0.209578, None),
    (14.52514, 0.782119, 1.816),  # 10
    (-5.0098, 0.111732, None),
    (4.00733, 1.428177, 1.816),
    (-2.27022, 0.391061, 1.9591),
    (-12.63447, 0.111732, None),
    (INF, 0.670391, 1.5163),  # 15
    (INF, 0.111732, None),
    (8.45282, 1.184413, 1.8061),
    (-21.83998, 0.52514, None),
    (INF, 0.636872, 1.5163),
    (INF, 0.558659, 1.5163),  # 20
    (INF, -0.0187, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9563040B2/example-4")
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
