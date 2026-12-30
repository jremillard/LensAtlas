"""Projection lens, 6 elements, 42.9 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 5.7656e-05, 9.0468e-07, 3.6597e-09, -3.6411e-10, 7.116e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.43, 2.2, 1.4875),  # 1
    (-22.22, 0.4, None),
    (-18.69, 1.0, 1.8075),
    (34.46, 0.5, None),
    (INF, 4.9, None),  # 5
    (95.97, 1.5, 1.6734),
    (-33.48, 1.5, None),
    (-4.84, 0.7, 1.6405),
    (-8.74, 9.9, None),
    (-9.15, 2.0, 1.6968),  # 10
    (-10.91, 9.6, None),
    (INF, 3.0, 1.5168),
    (INF, -2.613743, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134522A/example-1")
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
