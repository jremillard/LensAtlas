"""Dot projector lens, 4 lenses, 4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.5592, 0.20451, -0.76718, 0.13377, 3.0263, -7.9566, 0.0, 0.0),
    2: (0.0, 0.39981, -1.2211, 4.9526, -17.683, 3.8928, 50.109, -42.296),
    3: (0.0, 0.13489, -7.5732, 52.784, -887.73, 9883.1, -61758.0, 162680.0),
    4: (-23.2762, 3.0761, -21.121, 238.13, -2946.6, 26793.0, -137810.0, 297920.0),
    5: (-59.9999, -0.61013, 4.1908, -17.786, 53.101, -84.057, 33.219, 42.226),
    6: (3.9766, -0.40151, 0.24365, 18.245, -114.16, 338.74, -493.19, 284.08),
    7: (3.7315, -0.34922, -0.11731, 10.731, -59.213, 152.96, -192.17, 92.682),
    8: (-0.2036, -0.05822, -0.02941, -0.08088, 1.159, -4.7132, 7.4302, -4.3784),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9545, 0.611, 1.6337),  # 1
    (-14.0366, 0.4969, None),
    (-1.1836, 0.28, 1.74),
    (1.1399, 0.5675, None),
    (-2.1723, 0.3606, 1.526),  # 5
    (-1.7141, 0.068, None),
    (-2.0344, 0.446, 1.81),
    (-1.0563, -0.3911, None),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10969565B2/example-8")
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
