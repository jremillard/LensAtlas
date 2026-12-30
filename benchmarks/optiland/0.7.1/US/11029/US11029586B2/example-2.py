"""Ultra-short-throw projection lens with two mirrors, f/2.4, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.3  # no value depends on it
DISTANCE = 814.0  # of the object

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.000733642, 2.8215e-06, -4.19096e-07, 2.64321e-09, 2.86834e-11, -1.62285e-13, -2.43833e-15, 7.01885e-19, 1.19032e-20, 1.31361e-21, 1.53011e-23, 1.13026e-26, -1.57045e-27, -3.25104e-30, 0.0),
    2: (0.0, 0.0, 0.0, -2.74439e-07, 0.0, 5.77956e-12, 0.0, -9.97058e-16, 0.0, -3.6752e-19, 0.0, 7.17674e-23, 0.0, -6.15038e-27, 0.0, 0.0),
    3: (0.0, 0.0, 0.0, 3.33494e-06, 0.0, -1.80288e-09, 0.0, 1.79442e-12, 0.0, -6.3778e-16, 0.0, 1.98179e-26, 0.0, -4.65576e-24, 0.0, 0.0),
    4: (0.0, 0.0, 0.0, 1.16284e-06, 0.0, -1.48971e-09, 0.0, 1.93172e-12, 0.0, -7.38968e-16, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 0.0, 0.0, -1.24788e-05, 0.0, -1.35682e-08, 0.0, 3.84487e-11, 0.0, -1.62644e-13, 0.0, 2.35e-16, 0.0, 1.76957e-19, 0.0, -1.80338e-22),
    24: (0.0, 0.0, 0.0, -7.09397e-06, 0.0, -4.55208e-09, 0.0, -1.42999e-11, 0.0, 9.25963e-14, 0.0, -3.85513e-16, 0.0, 7.53107e-19, 0.0, -3.05828e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (409.29, -115.68, "mirror"),  # 1
    (94.71, 255.0, "mirror"),
    (-138.1, 2.5, 1.649),
    (70.63, 12.11, None),
    (-135.03, 7.06, 1.439),  # 5
    (-58.42, 30.01, None),
    (229.99, 6.5, 1.849),
    (-1973.04, 40.85, None),
    (329.38, 6.5, 1.85),
    (361.14, 65.01, None),  # 10
    (54.05, 6.76, 1.531),
    (-243.07, 4.09, None),
    (INF, 21.32, None),
    (-77.64, 3.18, 1.885),
    (175.1, 2.0, None),  # 15
    (36.55, 7.81, 1.439),
    (-47.16, 4.4, None),
    (-39.7, 1.5, 1.853),
    (33.05, 6.5, 1.621),
    (1910.01, 2.03, None),  # 20
    (60.98, 6.5, 1.893),
    (1427.68, 25.74, None),
    (334.36, 6.5, 1.565),
    (-48.8, 4.25, None),
    (INF, 37.0, 1.516),  # 25
    (INF, 19.5, 1.841),
    (INF, 8.5, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11029586B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
