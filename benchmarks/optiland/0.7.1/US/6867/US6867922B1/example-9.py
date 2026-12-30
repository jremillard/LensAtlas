"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 20
EPD = 1.0  # no value depends on it
DISTANCE = 98.214  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 3.765611e-08, 3.857832e-13, 2.140099e-17, -7.657e-22, 4.433241e-25, -4.391693e-29),
    8: (0.0, 1.066079e-07, 5.208923e-12, 1.839063e-16, 1.530801e-19, 9.302962e-24, -5.916181e-27),
    12: (0.0, 3.799718e-09, 2.913747e-14, -1.192573e-18, 3.79018e-22, -3.152611e-26, 1.892071e-30),
    18: (0.0, -2.09322e-08, -3.107989e-12, -1.945659e-16, -1.455401e-20, 1.127026e-24, -1.445302e-28),
    22: (0.0, 1.011214e-08, 2.021265e-13, 9.016095e-18, 2.046099e-22, 3.329047e-27, 3.174893e-31),
    25: (0.0, -5.788514e-09, -3.819654e-13, 8.070465e-19, -3.300433e-22, 7.913976e-27, -5.366459e-31),
    31: (0.0, -5.149679e-08, -5.336959e-12, 4.625129e-16, -1.392531e-20, 4.069475e-24, -4.957972e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.704, 1.5602),  # 1
    (-299.434, 1.0, None),
    (175.0, 23.792, 1.5602),
    (INF, 9.571, None),
    (145.117, 32.038, 1.5602),  # 5
    (100.0, 17.662, None),
    (INF, 11.0, 1.5602),
    (123.021, 20.788, None),
    (-161.438, 11.0, 1.5602),
    (154.557, 86.015, None),  # 10
    (INF, 35.66, 1.5602),
    (-212.876, 1.0, None),
    (766.932, 44.175, 1.5602),
    (-268.029, 1.0, None),
    (226.018, 41.814, 1.5602),  # 15
    (-1378.93, 63.794, None),
    (INF, 11.0, 1.5602),
    (167.725, 28.903, None),
    (-181.282, 11.0, 1.5602),
    (151.497, 109.955, None),  # 20
    (INF, 26.211, 1.5602),
    (-281.746, 1.0, None),
    (270.807, 44.763, 1.5602),
    (-760.019, 61.715, None),
    (272.524, 29.142, 1.5602),  # 25
    (INF, 1.0, None),
    (160.854, 31.901, 1.5602),
    (490.918, 1.0, None),
    (150.0, 47.0, 1.5602),
    (139.001, 12.403, None),  # 30
    (464.315, 23.386, 1.5602),
    (INF, 45.394, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867922B1/example-9")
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
