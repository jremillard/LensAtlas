"""Projection lens, 7 elements, 86.1 mm, f/3.6. Optiland 0.7.1.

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
    3: (0.0, 2.727e-06, 3.461e-09, -3.478e-12, 1.199e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (58.78, 3.0, 1.6968),  # 1
    (27.83, 4.62, None),
    (37.45, 3.5, 1.491),
    (37.42, 49.28, None),
    (93.21, 2.5, 1.7725),  # 5
    (42.14, 7.44, 1.69895),
    (245.08, 42.17, None),
    (-188.77, 3.0, 1.84666),
    (136.81, 10.2, 1.51633),
    (-64.42, 0.2, None),  # 10
    (492.26, 6.18, 1.6968),
    (-124.36, 181.300323, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5331462A/example-1")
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
