"""Miniature camera lens, 4 elements, 1.23 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.1908, -0.042396, 2.3251, -74.862, 1085.8, -8557.9, 27923.0, 48002.0, -605090.0, 1221100.0),
    2: (-90.0, -2.768, 10.695, -34.482, -386.77, 7357.6, -56272.0, 232350.0, -508350.0, 462320.0),
    3: (-19.1863, -1.77, 0.67473, -36.603, 510.04, -3669.8, 16307.0, -43546.0, 59893.0, -27477.0),
    4: (-4.0077, -0.14664, -5.8306, 42.487, -233.04, 1055.3, -3605.9, 8103.2, -10380.0, 5710.2),
    5: (90.0, 0.50684, -1.3504, 0.14834, 10.339, -45.346, 100.81, -165.9, 212.38, -137.7),
    6: (-3.7303, -1.1847, 8.6887, -54.293, 237.59, -684.83, 1274.5, -1467.1, 946.77, -261.18),
    7: (-90.0, -0.16775, -0.37565, -5.6867, 45.104, -153.79, 293.37, -323.26, 191.99, -47.506),
    8: (-4.0025, -0.40698, 0.63823, -0.89614, 0.9377, -0.71187, 0.38208, -0.13815, 0.030042, -0.0029293),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2216, 0.4503, 1.55),  # 1
    (13.0589, 0.0681, None),
    (1.2732, 0.3, 1.67),
    (1.1991, 0.1308, None),
    (30.0, 1.0522, 1.55),  # 5
    (-0.4369, 0.02, None),
    (-50.0, 0.4588, 1.55),
    (0.3903, 0.473, None),
    (INF, 0.21, 1.52),
    (INF, 0.424027, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12135467B2/table-8")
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
