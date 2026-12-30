"""Endoscope objective, 3 elements, 1 mm, f/2.717. Optiland 0.7.1.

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
    4: (0.0, -0.039304),
    7: (0.0, 0.11972),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3317, 1.883),  # 1
    (0.9017, 0.7839, None),
    (2.117, 0.8543, 1.92286),
    (-3.788, 0.0402, None),
    (INF, 0.4824, None),  # 5
    (3.0647, 0.5126, 1.816),
    (-4.2574, 0.0201, None),
    (INF, 0.5226, 1.52),
    (INF, 0.0201, None),
    (INF, 0.3317, 1.52287),  # 10
    (INF, 0.4322, None),
    (INF, 0.8342, 1.51633),
    (INF, -0.05043915, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223982A/embodiment-16")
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
