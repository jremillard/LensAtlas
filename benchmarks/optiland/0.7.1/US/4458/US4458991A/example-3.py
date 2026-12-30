"""Telephoto wide-angle lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    9: (0.0, -0.0050414, -9.4866e-05, 8.6028e-06, 5.5673e-07, -1.2427e-07, 2.3637e-10, 5.3662e-10, -2.2204e-11, 1.4175e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (44.68, 5.4, 1.6968),  # 1
    (64.82, 0.35, None),
    (31.52, 6.5, 1.56384),
    (111.28, 2.15, None),
    (-170.28, 2.74, 1.84666),  # 5
    (59.88, 5.61, None),
    (84.89, 7.96, 1.63636),
    (-81.1, 28.98, None),
    (-18.2, 5.02, 1.49171),
    (-25.39, 30.99628, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4458991A/example-3")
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
