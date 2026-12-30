"""Wide-angle projection lens with a long back distance, 40.5 mm, F/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 809.2232  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.8755e-07, 1.8026e-12, -1.3107e-13, 8.1066e-17, -1.9327e-20, 1.8622e-24),
    4: (0.0, 1.9799e-07, -5.4141e-10, 2.5665e-13, 1.765e-16, 1.0338e-19, -3.0784e-22),
    5: (0.0, 1.2025e-06, 7.1844e-10, 5.1745e-13, 3.9564e-16, 2.1664e-19, -3.0784e-22),
    18: (0.0, 1.6304e-06, 4.2299e-10, 6.0173e-13, -2.6955e-16, -1.3124e-19, 8.254e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (122.2828, 7.0, 1.49354),  # 1
    (42.2151, 30.883, None),
    (111.8497, 6.0, 1.49354),
    (46.1144, 27.3549, None),
    (245.3543, 10.0, 1.49354),  # 5
    (-148.5418, 16.0, None),
    (-336.6699, 2.5, 1.8108),
    (18.6212, 15.0, 1.81264),
    (62.8765, 1.0, None),
    (70.113, 14.0, 1.57829),  # 10
    (-23.7888, 2.0, 1.8108),
    (-206.8242, 23.1, None),
    (INF, -4.3878, None),
    (490.3304, 15.0, 1.51872),
    (-39.3481, 3.5, 1.81264),  # 15
    (-1039.843, 4.2183, None),
    (-118.0, 7.0, 1.49354),
    (-63.3925, 0.2, None),
    (-1029.789, 18.9556, 1.51872),
    (-57.1428, 0.0, None),  # 20
    (-177.7165, 18.147, 1.51872),
    (-61.2271, 170.0, None),
    (INF, 3.5, 1.51872),
    (INF, -0.0229, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218480A/table-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
