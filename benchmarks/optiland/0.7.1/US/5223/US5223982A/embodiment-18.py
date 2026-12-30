"""Endoscope objective, 3 elements, 1 mm, f/2.881. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    2: (0.0, -0.059647, 0.20602, 0.4105, 0.16288),
    3: (0.0, -0.19702, -0.013203, 0.072757, -0.14645),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2865, 1.883),  # 1
    (1.1064, 0.7092, None),
    (1.4467, 0.7163, 1.883),
    (-1.9231, 0.3582, None),
    (INF, 0.0215, None),  # 5
    (5.5434, 0.4441, 1.72916),
    (-2.4913, 0.0143, None),
    (INF, 0.4441, 1.52),
    (INF, 0.0215, None),
    (INF, 0.2865, 1.52287),  # 10
    (INF, 0.351, None),
    (INF, 0.7163, 1.51633),
    (INF, -0.0597271, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223982A/embodiment-18")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
