"""Zoom lens, 9 elements, 1 to 2.98 mm, f/2.78 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14, d19
    1: (2.92, 2.17, 0.080456),
    2: (0.92, 3.41, 0.075789),
    3: (0.25, 4.64, 0.077786),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.0390048, 0.0855478, -0.352446, 0.528091, -0.297792),
    8: (0.0, -0.0241197, 0.0174507, 0.0, 0.0, 0.0),
    15: (0.0, -0.0530968, -0.0980294, 0.170223, -0.285852, 0.185253),
}  # fmt: skip


def rows(d6, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (7.471, 0.21, 1.6747),  # 1
        (1.392, 0.29, None),
        (-8.099, 0.13, 1.72342),
        (1.731, 0.19, None),
        (2.191, 0.32, 1.84666),  # 5
        (137.077, d6, None),
        (INF, 0.0, None),
        (1.335, 0.38, 1.6935),
        (-5.33, 0.05, None),
        (-2.015, 0.14, 1.517417),  # 10
        (1.319, 0.08, None),
        (7.466, 0.08, 1.84666),
        (1.351, 0.35, 1.772499),
        (-1.958, d14, None),
        (2.272, 0.27, 1.58313),  # 15
        (-7.923, 0.08, 1.698947),
        (-31.691, 0.08, None),
        (INF, 0.43, 1.54427),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545819B1/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
