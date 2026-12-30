"""Projection television lens, F/0.95, with the face plate of the tube. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1255.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.96, -3.42e-08, -2.68e-11, 4.74e-15, -4.01e-19),
    3: (0.0, 1.16e-07, -2.94e-11, 3.76e-16, -1.99e-19),
    6: (0.0, 1.01e-06, -8.43e-10, 4.95e-13, -1.17e-16),
    7: (-0.3, 7.57e-07, -1.38e-10, 1.7e-13, -1.02e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (242.7, 10.0, 1.4936),  # 1
    (INF, 115.0, None),
    (101.1, 32.0, 1.4936),
    (-230.0, 1.11, None),
    (80.8, 20.0, 1.4936),  # 5
    (100.0, 51.0, None),
    (-64.0, 5.0, 1.4936),
    (INF, 8.4, None),
    (INF, 10.0, 1.5403),
    (5000.0, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4620773A/table-3")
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
