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
    2: (0.0, -1.0265e-06, -1.4379e-09, 8.2335e-12, -7.051e-14, 2.5103e-16, -2.0137e-18, 5.8398e-21),
    8: (0.0, 1.0265e-06, 1.4379e-09, -8.2335e-12, 7.051e-14, -2.5103e-16, 2.0137e-18, -5.8398e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (34.279, 5.3, 1.62135),  # 1
    (59.6, 0.5, None),
    (24.283, 3.22, 1.75),
    (19.571, 7.52, None),
    (INF, 7.52, None),  # 5
    (-19.571, 3.22, 1.75),
    (-24.283, 0.5, None),
    (-59.6, 5.3, 1.62135),
    (-34.279, 283.12, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5050973A/embodiment-3")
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
