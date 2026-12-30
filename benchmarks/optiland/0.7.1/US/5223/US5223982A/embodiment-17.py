"""Endoscope objective, 3 elements, 1 mm, f/2.791. Optiland 0.7.1.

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
    6: (0.0, -0.074331),
    7: (0.0, 0.067664),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3876, 1.883),  # 1
    (1.021, 0.7969, None),
    (2.5204, 0.8105, 1.92286),
    (18.3305, 0.0376, None),
    (INF, 0.4867, None),  # 5
    (2.8587, 0.5012, 1.603),
    (-1.2734, 0.0159, None),
    (INF, 0.499, 1.52),
    (INF, 0.0241, None),
    (INF, 0.3219, 1.52287),  # 10
    (INF, 0.837, None),
    (INF, 0.8048, 1.51633),
    (INF, -0.002163578, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223982A/embodiment-17")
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
