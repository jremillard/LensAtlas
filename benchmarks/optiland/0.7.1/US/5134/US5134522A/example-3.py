"""Projection lens, 6 elements, 42.9 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, 4.9687e-05, 4.5787e-06, -1.9724e-07, 4.8213e-09, -4.4311e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.37, 2.2, 1.4875),  # 1
    (-21.59, 1.0, 1.8075),
    (28.29, 0.5, None),
    (INF, 5.0, None),
    (87.58, 1.5, 1.6734),  # 5
    (-23.35, 1.5, None),
    (-5.03, 0.7, 1.6405),
    (-9.74, 7.1, None),
    (-11.58, 2.0, 1.6968),
    (-17.53, 12.5, None),  # 10
    (INF, 3.0, 1.5168),
    (INF, -2.687684, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134522A/example-3")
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
