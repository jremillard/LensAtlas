"""Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -5.5955e-07, -1.3018e-09, 5.0661e-12, -9.2296e-15, 2.3541e-16, -2.4566e-18, 5.5916e-21),
    8: (0.0, 5.5955e-07, 1.3018e-09, -5.0661e-12, 9.2296e-15, -2.3541e-16, 2.4566e-18, -5.5916e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.597, 6.19, 1.6583),  # 1
    (59.783, 0.3, None),
    (27.457, 3.28, 1.7552),
    (21.098, 9.09, None),
    (INF, 9.09, None),  # 5
    (-21.098, 3.28, 1.7552),
    (-27.457, 0.3, None),
    (-59.783, 6.19, 1.6583),
    (-33.597, 280.314, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5050973A/embodiment-1")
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
