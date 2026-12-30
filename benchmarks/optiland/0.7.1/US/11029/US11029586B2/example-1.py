"""Ultra-short-throw projection lens with two mirrors, f/2.4, example 1. Optiland 0.7.1.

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
    1: (0.0, 0.00111407, 1.72358e-07, -4.36141e-07, 2.6431e-09, 3.01797e-11, -1.50664e-13, -2.43902e-15, -3.38832e-19, -2.69629e-21, 1.20965e-21, 1.54068e-23, 2.4378e-26, -1.39806e-27, -3.83102e-30, 0.0),
    2: (0.0, 0.0, 0.0, -2.77041e-07, 0.0, 5.6082e-12, 0.0, -5.76048e-16, 0.0, -3.90997e-19, 0.0, 6.7372e-23, 0.0, -5.0966e-27, 0.0, 0.0),
    3: (0.0, 0.0, 0.0, 3.13061e-06, 0.0, -1.3637e-09, 0.0, 1.8958e-12, 0.0, -9.15675e-16, 0.0, 1.98179e-26, 0.0, -1.0943e-22, 0.0, 0.0),
    4: (0.0, 0.0, 0.0, 1.63954e-06, 0.0, -1.43103e-09, 0.0, 2.22485e-12, 0.0, -1.29293e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 0.0, 0.0, -1.22479e-05, 0.0, -1.26972e-08, 0.0, 4.07061e-11, 0.0, -1.59185e-13, 0.0, 2.35e-16, 0.0, 1.76957e-19, 0.0, -2.59501e-22),
    24: (0.0, 0.0, 0.0, -7.10503e-06, 0.0, -4.0002e-09, 0.0, -1.31081e-11, 0.0, 9.52609e-14, 0.0, -3.85513e-16, 0.0, 7.53107e-19, 0.0, -3.71658e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (362.59, -125.28, "mirror"),  # 1
    (96.85, 271.0, "mirror"),
    (-73.24, 2.5, 1.583),
    (105.1, 9.13, None),
    (-120.0, 6.55, 1.487),  # 5
    (-52.83, 10.24, None),
    (634.7, 6.5, 1.839),
    (-1973.04, 24.69, None),
    (131.03, 6.5, 1.85),
    (219.92, 64.25, None),  # 10
    (68.56, 6.5, 1.496),
    (-142.65, 4.0, None),
    (INF, 24.89, None),
    (-70.08, 3.63, 1.877),
    (290.78, 2.0, None),  # 15
    (37.2, 7.99, 1.497),
    (-49.59, 4.62, None),
    (-39.9, 1.5, 1.857),
    (30.1, 6.5, 1.628),
    (424.31, 2.0, None),  # 20
    (63.41, 6.5, 1.893),
    (-848.38, 26.59, None),
    (-1067.56, 6.5, 1.583),
    (-44.19, 4.25, None),
    (INF, 37.0, 1.516),  # 25
    (INF, 19.5, 1.841),
    (INF, 8.5, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11029586B2/example-1")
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
