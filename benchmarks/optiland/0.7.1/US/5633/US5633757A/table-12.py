"""Projection lens for a television tube, 88.854 mm, six lenses. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.979603, -7.759e-08, -3.76e-10, 4.158e-14, 5.735e-18),
    2: (3.443852, -5.298e-08, -4.468e-10, 1.225e-13, -9.121e-18),
    4: (-2.028168, -4.095e-08, -1.209e-11, -6.173e-14, -2.029e-17),
    5: (-1.592399, 1.854e-08, -1.559e-10, -2.062e-14, -1.821e-17),
    9: (-1650.645354, -1.206e-07, 6.508e-10, 1.161e-13, -1.683e-16),
    10: (6.43883, 1.338e-06, 2.611e-10, 5.949e-13, -2.854e-16),
    11: (0.391387, -3.605e-07, -2e-10, 5.406e-13, -1.133e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (83.31297, 8.0, 1.4915),  # 1
    (113.05977, 26.860717, None),
    (INF, 0.0, None),
    (-97.69183, 8.0, 1.4915),
    (-97.51246, 0.191678, None),  # 5
    (74.19931, 24.035511, 1.6),
    (-103.81774, 3.5, 1.6938),
    (-219.5759, 15.829046, None),
    (-788.22253, 8.0, 1.4915),
    (-156.39496, 34.087534, None),  # 10
    (-50.0, 3.5, 1.5),
    (-52.0, 9.0, 1.4392),
    (INF, 14.1, 1.5399),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633757A/table-12")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
