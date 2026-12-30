"""Projection television lens 116.6 mm f/1.0 with three plastic lenses and room for a mirror. Optiland 0.7.1.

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
    1: (1.326, -1.284e-07, 7.793e-12, -2.784e-15, 1.84e-19),
    3: (0.0001, -2.543e-08, 2.858e-12, -4.865e-17, -1.098e-19),
    4: (-5.183, 2.749e-07, 7.423e-11, -4.456e-14, 7.464e-18),
    5: (-5.599, -5.975e-06, 1.467e-09, 3.204e-13, -4.199e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (201.71, 16.0, 1.492),  # 1
    (INF, 114.0, None),
    (68.84, 32.5, 1.492),
    (-196.58, 58.85, None),
    (-44.84, 3.0, 1.492),  # 5
    (INF, 0.2663976, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4526442A/table-3")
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
