"""Endoscope objective, 4 elements, 1 mm, f/2.494. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 0.29486, 0.13571, 0.023763),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3002, 1.883),  # 1
    (0.9103, 0.5205, None),
    (3.9628, 1.2467, 1.72916),
    (-1.2961, 0.079, None),
    (INF, 0.316, 1.52287),  # 5
    (INF, 0.0237, None),
    (INF, 0.4897, 1.52),
    (INF, 0.079, None),
    (1.7906, 0.8284, 1.6968),
    (-1.0424, 0.2079, 1.84666),  # 10
    (-12.3458, 0.079, None),
    (INF, 0.316, 1.52287),
    (INF, 0.3474, None),
    (INF, 0.7899, 1.51633),
    (INF, -0.09807952, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296971A/embodiment-10")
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
