"""Projection lens, 9 elements, 10.604 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.8, -1.6282e-05, -2.8393e-08, -8.6959e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (102.093, 2.5, 1.497),  # 1
    (18.897, 5.2, None),
    (24.049, 3.5, 1.493),
    (14.977, 35.0, None),
    (INF, 0.0, None),  # 5
    (22.125, 1.7, 1.618),
    (10.676, 1.6, None),
    (13.113, 3.0, 1.7552),
    (313.074, 2.2, None),
    (INF, 3.0, None),  # 10
    (INF, 1.3, None),
    (-26.785, 1.3, 1.7552),
    (15.268, 5.2, 1.618),
    (-21.152, 0.5, None),
    (-402.914, 1.0, 1.6815),  # 15
    (21.671, 3.0, None),
    (663.887, 4.0, 1.4931),
    (-20.309, 0.3, None),
    (29.119, 6.9, 1.4931),
    (-29.298, 3.0, None),  # 20
    (INF, 24.0, 1.5168),
    (INF, 3.2, None),
    (INF, 2.75, 1.47069),
    (INF, 1.41421, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6583940B2/embodiment-1")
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
