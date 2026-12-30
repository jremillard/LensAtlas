"""Projection lens, 10 elements, 60.485 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-68.8094, -6.05128e-07, 3.42775e-10, -2.2347e-14, -2.41516e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (106.598, 3.0, 1.59143),  # 1
    (59.404, 10.0, None),
    (139.842, 10.5, 1.62408),
    (-313.535, 0.2, None),
    (96.488, 3.0, 1.66152),  # 5
    (38.226, 43.08, None),
    (-200.746, 2.0, 1.6966),
    (25.909, 7.0, 1.62408),
    (3333.867, 63.58, None),
    (-159.942, 2.0, 1.79192),  # 10
    (176.784, 8.5, 1.51825),
    (-80.919, 0.3, None),
    (-408.57, 6.7, 1.51825),
    (-96.022, 0.2, None),
    (271.191, 8.5, 1.51825),  # 15
    (-99.308, 165.0, None),
    (INF, 8.0, 1.49383),
    (-106.476, 8.454986, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/table-7")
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
