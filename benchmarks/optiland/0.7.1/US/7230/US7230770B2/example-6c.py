"""Projection lens for flat display panels, wide angle. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it
DISTANCE = 599.257  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 8.418811e-07, 8.18624e-10, 1.108474e-12, -1.824174e-16, -3.571742e-19, 2.720491e-22),
    2: (-1.0, 3.549935e-06, 8.449522e-10, -3.380142e-12, 1.522337e-15, 1.661974e-16, -2.390803e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (68.0217, 6.0, 1.491738),  # 1
    (19.1531, 23.16647, None),
    (-198.7631, 2.5, 1.617998),
    (18.2449, 30.50182, None),
    (INF, 25.0, None),  # 5
    (34.4684, 3.0, 1.805181),
    (113.4169, 1.0, None),
    (INF, 6.20683, None),
    (INF, 10.79594, None),
    (INF, 4.2, None),  # 10
    (74.9189, 5.5, 1.496998),
    (-15.9984, 1.2, 1.834803),
    (59.1066, 0.7, None),
    (30.6063, 6.6, 1.56384),
    (-30.6063, 0.2, None),  # 15
    (318.8753, 1.2, 1.803996),
    (16.4514, 8.4, 1.496998),
    (-54.864, 0.2, None),
    (24.0116, 6.0, 1.496998),
    (-110.2028, 6.0, None),  # 20
    (INF, 23.0, 1.5168),
    (INF, 5.5, None),
    (INF, 3.0, 1.5094),
    (INF, 0.47998, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230770B2/example-6c")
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
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
