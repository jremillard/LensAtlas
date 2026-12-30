"""Projection television lens, 85 mm, NA 0.385, three aspheric surfaces. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -1.32602e-06, 8.93281e-10, -1.25369e-12, 5.75593e-16, -1.12343e-19),
    6: (-1.0, 7.53203e-08, -1.12248e-10, 4.40464e-14, -7.4077e-18, 1.40561e-21),
    7: (-1.0, -3.5874e-06, 6.1317e-10, 1.14572e-13, -3.26357e-16, 4.36284e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (102.60578, 10.0, 1.49),  # 1
    (115.8749, 21.08, None),
    (98.09692, 3.0, 1.625),
    (52.63158, 33.4, 1.592),
    (-82.64463, 0.22, 1.57),  # 5
    (-76.827102, 60.93, None),
    (-43.047042, 3.0, 1.49),
    (INF, 2.685584, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5016994A/figure-4")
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
