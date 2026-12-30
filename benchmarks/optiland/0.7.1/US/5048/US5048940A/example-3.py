"""Projection television lens with liquid cooling, 102.7 mm F/1.1, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.543  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1595, -3.5008e-07, 9.52302e-12, -3.82344e-14, -3.43237e-19),
    2: (42.887, 2.29946e-07, -2.1284e-11, -1.3996e-14, -1.45713e-17),
    3: (100.0, -1.02834e-07, -1.92001e-11, -4.82562e-15, -1.02498e-17),
    4: (-4.4996, 5.38314e-08, -6.59256e-11, -2.59921e-14, 6.09286e-18),
    10: (0.7944, -4.74015e-07, -1.11628e-09, -1.88371e-14, 1.28497e-16),
    11: (2.2086, 2.19364e-07, -1.21134e-09, 1.67684e-13, 7.7682e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (115.179, 12.0, 1.49425),  # 1
    (392.374, 12.9, None),
    (-8506.997, 3.5, 1.59061),
    (90.346, 1.5, None),
    (115.583, 15.0, 1.51841),  # 5
    (-1418.18, 18.01, None),
    (80.961, 37.0, 1.59162),
    (-94.837, 3.0, 1.62444),
    (-245.336, 11.18, None),
    (259.737, 5.0, 1.49425),  # 10
    (812.426, 48.87, None),
    (-57.855, 4.0, 1.62444),
    (INF, 10.99, 1.41),
    (INF, 12.34, 1.5423),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5048940A/example-3")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
