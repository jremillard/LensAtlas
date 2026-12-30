"""Miniature camera lens, 4 elements, 2.7 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3375, 0.0054245, -0.10041, 1.2427, -5.8561, 12.857, -13.611, 5.3755),
    2: (40.2114, -0.062944, 0.020953, -1.661, 9.0631, -25.445, 34.154, -18.264),
    4: (90.7449, -0.15221, -0.74008, 1.6603, -5.4391, 14.329, -26.241, 20.37),
    5: (-66.3022, -0.030623, -0.21759, -2.0148, 8.9557, -17.477, 16.545, -5.901),
    6: (-0.8436, 0.7213, -2.0229, 3.3343, -3.9645, 5.6109, -5.105, 1.7554),
    7: (-2.7512, -0.13583, -0.91099, 4.0056, -9.5078, 12.635, -8.2627, 2.0973),
    8: (-1.3795, -0.46117, 0.46443, -0.38262, 0.22156, -0.081472, 0.016596, -0.001396),
    9: (-6.0289, -0.10127, 0.022482, 0.011127, -0.017628, 0.0089352, -0.0022018, 0.00021299),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4684, 0.4413, 1.53),  # 1
    (5.2459, 0.0706, None),
    (INF, 0.4499, None),
    (-7.909, 0.235, 1.53),
    (-8.0, 0.2257, None),  # 5
    (-0.8016, 0.4164, 1.62),
    (-0.7398, 0.035, None),
    (1.1271, 0.3895, 1.62),
    (0.863, 0.6101, None),
    (INF, 0.61, 1.52),  # 10
    (INF, 0.41125, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112589B2/table-1")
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
