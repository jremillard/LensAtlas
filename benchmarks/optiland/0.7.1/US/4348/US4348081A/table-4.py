"""Projection lens for a television tube, 86.04 mm, F/0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -7.191e-07, -9.177e-12, -4.67e-14, -1.791e-18),
    3: (-1.0, -1.232e-08, -6.531e-12, -2.263e-15, -8.525e-19),
    5: (-1.0, 2.028e-07, 1.26e-10, 2.751e-14, 2.374e-18),
    7: (-5.599, -1.143e-05, 9.417e-09, -6.63e-12, 2.404e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (95.35, 11.52, 1.492),  # 1
    (1924.8, 42.33, None),
    (129.91, 27.8, 1.492),
    (-118.98, 0.0, None),
    (148.38, 10.97, 1.492),  # 5
    (13409.13, 37.84, None),
    (-38.03, 2.0, 1.492),
    (INF, 0.07, None),
    (INF, 9.0, 1.501),
    (INF, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348081A/table-4")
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
