"""Projection lens for a television tube, 85.69 mm, F/0.85. Optiland 0.7.1.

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
    1: (1.326, -7.347e-07, -2.408e-11, -4.894e-14, -1.35e-18),
    4: (-5.183, -1.49e-07, -1.751e-11, 1.181e-14, 2.882e-18),
    6: (0.01, -6.043e-07, -1.634e-10, -8.278e-15, 1.713e-17),
    7: (-5.599, -1.266e-05, 1.026e-08, -6.781e-12, 2.26e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (93.53, 13.13, 1.492),  # 1
    (INF, 41.46, None),
    (125.97, 26.84, 1.492),
    (-100.19, 0.1, None),
    (202.04, 11.21, 1.492),  # 5
    (4197.97, 35.41, None),
    (-34.63, 2.0, 1.492),
    (INF, 0.07, None),
    (INF, 9.0, 1.501),
    (INF, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348081A/table-6")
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
