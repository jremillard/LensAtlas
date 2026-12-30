"""Miniature camera lens, 5 elements, 2.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.099  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-93.1121, -0.28904, -0.44901, -0.85335, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (15.2584, -0.60827, -6.1879, 36.238, -134.44, 298.08, -267.57, 0.0, 0.0, 0.0),
    4: (-88.8751, 0.7733, -9.2915, 34.858, -174.85, 884.33, -3175.0, 7403.0, -9668.9, 5224.5),
    5: (18.4831, 1.2842, -4.8828, 2.5233, 45.38, -228.41, 572.89, -890.45, 852.47, -373.34),
    6: (-4.175, -0.59668, 0.37938, -1.1803, 18.597, -74.162, 127.39, -121.78, 83.177, -33.925),
    7: (-7.0648, -0.37506, 0.876, -3.1807, 10.209, -17.05, 6.9388, 16.477, -22.332, 8.3082),
    8: (2.1991, 0.32754, 0.11116, -2.148, 8.6864, -19.051, 26.371, -23.194, 11.872, -2.6905),
    9: (-2.2799, 0.21394, -2.1122, 7.6183, -18.004, 28.52, -29.527, 19.162, -7.0252, 1.1009),
    10: (-0.9812, -0.49607, 0.47131, -0.56712, 0.55573, -0.37986, 0.1727, -0.050185, 0.0085256, -0.00064564),
    11: (-3.9158, -0.12791, 0.038482, 0.0055971, -0.019139, 0.014684, -0.0065545, 0.0017622, -0.00026277, 1.6652e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.014, None),  # 1
    (7.4724, 0.37, 1.55),
    (-20.3821, 0.0929, None),
    (5.3472, 0.22, 1.55),
    (-4.4514, 0.02, None),  # 5
    (1.4054, 0.22, 1.68),
    (1.0945, 0.2796, None),
    (-1.961, 0.87, 1.55),
    (-0.5874, 0.02, None),
    (1.17, 0.3362, 1.67),  # 10
    (0.5146, 0.5621, None),
    (INF, 0.21, 1.52),
    (INF, 0.3201, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12399348B2/example-6")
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
