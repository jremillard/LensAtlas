"""Miniature camera lens, 2 elements, 6.01 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.731898, 0.00157031, 3.83063e-05, 0.0, 0.0),
    2: (-1.25657, -0.0146472, 0.00274962, 0.0, 0.0),
    3: (-0.970902, -0.0682295, 0.0148957, -0.000358825, -0.000409921),
    4: (-8.5578, -0.00154062, -0.00829566, 0.00244783, -0.000228862),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.338, 5.77, 1.55),  # 1
    (12.011, 0.5, None),
    (3.027, 1.0, 1.55),
    (2.648, 0.5, None),
    (INF, 0.7, 1.51633),  # 5
    (INF, 0.25047, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-4")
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
