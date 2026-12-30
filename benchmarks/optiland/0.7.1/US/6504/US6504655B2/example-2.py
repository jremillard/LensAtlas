"""Wide converter, 16 elements, 3.736 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (0.0, 0.00029906, -3.2206e-06, 2.7902e-07, -7.9353e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (469.2325, 3.0, 1.51633),  # 1
    (-469.2325, 0.2, None),
    (48.8078, 2.0, 1.7725),
    (22.4968, 5.6, None),
    (86.4408, 2.0, 1.7725),  # 5
    (18.8926, 9.2, None),
    (23.7015, 6.0, 1.57501),
    (-74.3906, 0.6, None),
    (INF, 1.0, 1.5168),
    (INF, 4.204, None),  # 10
    (22.2121, 1.1, 1.8061),
    (8.6992, 2.85, None),
    (-40.9154, 1.0, 1.5168),
    (8.3011, 3.0, 1.84666),
    (20.0294, 19.833, None),  # 15
    (INF, 1.0, None),
    (32.0291, 1.8, 1.8061),
    (-179.4433, 0.1, None),
    (9.4557, 5.0, 1.67003),
    (-12.702, 3.95, 1.84666),  # 20
    (7.7984, 1.2, None),
    (-1708.3816, 1.75, 1.80518),
    (-31.0757, 0.8, None),
    (12.0582, 2.3, 1.835),
    (63.5771, 3.0, None),  # 25
    (111.2911, 1.9, 1.66547),
    (-22.0165, 1.0, None),
    (INF, 2.9, 1.5168),
    (INF, 1.6, None),
    (INF, 0.8, 1.5168),  # 30
    (INF, 1.215464, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6504655B2/example-2")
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
