"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 21
EPD = 1.0  # no value depends on it
DISTANCE = 64.4  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.827721e-07, 8.436255e-12, -1.730566e-16, -2.453104e-20, 2.28913e-24),
    3: (0.0, -1.541073e-07, 9.297673e-12, 1.09275e-16, -6.194075e-20, 3.780862e-24),
    7: (0.0, -3.457815e-09, -4.045005e-13, 8.65208e-19, 1.619763e-22, -2.365878e-26),
    11: (0.0, -3.488911e-08, 2.531397e-12, 4.332109e-16, 5.967441e-22, 9.32188e-24),
    19: (0.0, -1.64597e-08, 8.2804e-13, 2.969915e-17, -8.774617e-22, -1.320677e-26),
    25: (0.0, 5.665653e-09, 1.466511e-13, 2.030552e-19, 7.156711e-25, 6.628893e-28),
    34: (0.0, -1.182366e-08, -8.975848e-12, -2.065253e-15, -1.730388e-19, -1.610493e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 21.483, 1.5602),  # 1
    (-271.019, 30.857, None),
    (-186.431, 11.0, 1.5602),
    (377.095, 90.975, None),
    (INF, 35.43, 1.5602),  # 5
    (-185.0, 0.7, None),
    (151.07, 39.238, 1.5602),
    (1525.179, 108.989, None),
    (-184.857, 11.0, 1.5602),
    (158.888, 22.082, None),  # 10
    (-115.966, 11.0, 1.5602),
    (200.996, 49.352, None),
    (1443.076, 22.804, 1.5602),
    (-240.0, 0.7, None),
    (592.928, 23.665, 1.5602),  # 15
    (-355.05, 0.7, None),
    (625.018, 20.144, 1.5602),
    (-499.23, 50.0, None),
    (-250.0, 11.0, 1.5602),
    (277.792, 12.891, None),  # 20
    (INF, 82.481, None),
    (-1590.684, 20.499, 1.5602),
    (-351.242, 0.7, None),
    (404.653, 33.976, 1.5602),
    (-683.152, 9.822, None),  # 25
    (209.688, 43.949, 1.5602),
    (6079.638, 0.7, None),
    (180.0, 34.764, 1.5602),
    (822.298, 0.7, None),
    (126.16, 36.259, 1.5602),  # 30
    (255.231, 7.763, None),
    (787.363, 11.0, 1.5602),
    (80.0, 25.213, None),
    (105.503, 32.765, 1.5602),
    (223.176, 20.999, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867922B1/example-26")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
