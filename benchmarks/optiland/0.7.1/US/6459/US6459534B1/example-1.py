"""Lithography lens for 193 nm, NA 0.65, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.169489e-07, 5.521468e-12, -1.313218e-16, 1.023595e-20, -1.793948e-26),
    5: (0.0, 7.740697e-09, 1.228082e-12, 1.550282e-17, -6.688531e-22, -4.046791e-26),
    11: (0.0, -6.762574e-08, 1.295253e-11, 1.273198e-15, -1.120656e-19, 1.475317e-23),
    15: (0.0, -5.70461e-08, -1.735874e-12, 3.590224e-16, -3.791498e-20, 4.26875e-23),
    20: (0.0, 1.749556e-08, 2.878338e-13, -1.238659e-19, -1.863774e-22, 1.950744e-27),
    24: (0.0, -1.202552e-08, -1.84567e-13, 7.92657e-18, -1.467677e-22, 1.190929e-27),
    28: (0.0, 4.480818e-09, 1.806535e-13, -1.700337e-17, -1.029084e-22, -1.669734e-26),
    33: (0.0, 1.562171e-09, 2.601211e-12, -8.16548e-16, -7.681084e-20, -3.567106e-23),
    34: (0.0, 8.993015e-09, 1.089272e-11, -1.33043e-15, -7.492539e-20, -1.577428e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 11.0, 1.5602),  # 1
    (241.465, 56.884, None),
    (267.828, 25.258, 1.5602),
    (-2696.927, 22.315, None),
    (355.072, 19.305, 1.5602),  # 5
    (INF, 1.048, None),
    (154.997, 29.861, 1.5602),
    (982.874, 18.031, None),
    (166.757, 21.426, 1.5602),
    (237.897, 43.147, None),  # 10
    (-132.031, 11.0, 1.5602),
    (INF, 13.161, None),
    (-127.448, 11.0, 1.5602),
    (112.752, 30.387, None),
    (-130.28, 14.551, 1.5602),  # 15
    (INF, 16.1, None),
    (2738.653, 17.304, 1.5602),
    (-355.68, 57.482, None),
    (628.158, 35.237, 1.5602),
    (-279.154, 5.005, None),  # 20
    (767.583, 21.509, 1.5602),
    (-814.76, 78.543, None),
    (INF, 129.473, None),
    (401.982, 22.13, 1.5602),
    (INF, 1.647, None),  # 25
    (231.031, 37.985, 1.5602),
    (2335.067, 2.206, None),
    (216.165, 29.443, 1.5602),
    (616.097, 3.999, None),
    (142.25, 41.935, 1.5602),  # 30
    (441.153, 12.344, None),
    (INF, 13.525, 1.5602),
    (174.747, 6.283, None),
    (369.487, 33.703, 1.5602),
    (INF, 35.773, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6459534B1/example-1")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
