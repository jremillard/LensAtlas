"""Projection lens, 4 elements, 171.43 mm, f/1.33. Optiland 0.7.1.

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
    2: (0.0, 3.0934e-08, 5.9278e-12, -7.0601e-16, 2.1278e-20),
    6: (88.047, 5.9616e-08, -1.0784e-12, 3.9477e-16, 1.576e-21),
    7: (-0.71157, -3.4235e-08, -3.0137e-12, 3.7508e-16, 3.6291e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 4.0, 1.49305),  # 1
    (INF, 162.0, None),
    (185.9, 30.0, 1.51841),
    (-370.358, 0.5, None),
    (520.0, 10.5, 1.49305),  # 5
    (-908.15, 177.0, None),
    (-77.72, 4.0, 1.5871),
    (-91.5, 5.83, 1.4058),
    (INF, 10.0, 1.54),
    (INF, 0.05520238, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889417A/embodiment-1")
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
