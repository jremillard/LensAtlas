"""Zoom lens, 7 elements, 68 mm, f/5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    14: (0.0, -0.0153291, -4.72638e-05, 3.27066e-07, -2.08236e-09, 3.52689e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.941, 2.6, 1.7725),  # 1
    (32.626, 0.9, None),
    (-36.6, 1.0, 1.76182),
    (-132.717, 2.19, None),
    (18.05, 1.0, 1.76182),  # 5
    (14.093, 1.0, None),
    (-41.95, 1.12, 1.7725),
    (-24.847, 0.6, None),
    (INF, 1.49, None),
    (38.57, 2.0, 1.4059),  # 10
    (INF, 1.7, 1.84666),
    (-626.303, 18.14, None),
    (-13.048, 1.6, 1.6583),
    (INF, 21.05567, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4874230A/embodiment-4-68-mm")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
