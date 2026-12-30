"""Endoscope objective, 3 elements, 1 mm, f/2.81. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4
    4: (0.0, 0.0053786),
    6: (0.0, -0.12945),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3167, 1.883),  # 1
    (0.952, 0.7852, None),
    (1.3451, 0.832, 1.883),
    (8.206, 0.4819, None),
    (INF, 0.0238, None),  # 5
    (1.8507, 0.4933, 1.72916),
    (-3.1601, 0.0156, None),
    (INF, 0.4909, 1.52),
    (INF, 0.0238, None),
    (INF, 0.3167, 1.52287),  # 10
    (INF, 0.8234, None),
    (INF, 0.7918, 1.51633),
    (INF, -0.485216, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223982A/embodiment-14")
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
