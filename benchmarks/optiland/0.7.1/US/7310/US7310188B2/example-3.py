"""Projection lens with plastic aspheres, 53 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.10671, -0.034241, -0.074917, 0.080334),
    4: (0.0, 0.0023882, -0.13119, -0.16157, 0.025907),
    11: (-0.0008, 0.16541, 0.11115, 0.21478, -0.037395),
    12: (0.0065, 0.17754, 0.18319, 0.020472, 0.45283),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-29.5273, 0.0691, 1.49601),  # 1
    (1.2465, 0.1322, None),
    (2.2861, 0.1234, 1.51007),
    (0.965, 1.0892, None),
    (2.7715, 0.2634, 1.8),  # 5
    (-3.6643, 0.5427, None),
    (INF, 1.4664, None),
    (-0.9148, 0.0449, 1.7496),
    (3.4055, 0.2473, 1.76264),
    (-1.2415, 0.2913, None),  # 10
    (4.6813, 0.3386, 1.51007),
    (-3.5887, 0.0099, None),
    (1.8875, 0.3786, 1.63001),
    (-18.925, 0.5797, None),
    (INF, 1.2087, 1.51633),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7310188B2/example-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
