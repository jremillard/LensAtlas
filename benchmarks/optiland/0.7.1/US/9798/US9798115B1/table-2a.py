"""Tiny wafer lens for endoscopes, 0.377 mm f/3, field 110 degrees, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.019  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.9938, 2.4879, -295.0964, 6995.0508, -89494.648, 434408.13, 0.0),
    4: (-5.2191, 6.7075, -175.1863, 4531.8931, -131437.42, 1443868.4, 0.0),
    8: (-12.6263, -47.3573, 1770.8289, -50302.723, 989619.0, -11133684.0, 53006285.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.517),  # 1
    (INF, 0.02, 1.511),
    (0.235, 0.1854, None),
    (0.3923, 0.1045, 1.61),
    (INF, 0.155, 1.517),  # 5
    (INF, 0.25, 1.517),
    (INF, 0.1491, 1.511),
    (-0.2713, 0.05, None),
    (INF, 0.305, 1.517),
    (INF, 0.4, 1.517),  # 10
    (INF, 0.045, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9798115B1/table-2a")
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
out["ttl"] = None  # this program cannot calculate it
print(json.dumps(out))
