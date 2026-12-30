"""Camera lens, 15 elements, 235 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    21: (0.0, 8.92e-07, -9.5405e-10),
    22: (0.0, 1.258e-06, -7.9657e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (99.733, 12.746, 1.4952),  # 1
    (-269.652, 0.335, None),
    (88.135, 11.551, 1.4952),
    (-1107.432, 2.007, None),
    (-349.051, 2.947, 1.6942),  # 5
    (111.117, 62.136, None),
    (-144.374, 1.992, 1.65446),
    (-270.676, 1.075, None),
    (74.63, 3.186, 1.60331),
    (267.072, 2.39, None),  # 10
    (-398.1, 5.178, 1.71736),
    (-43.343, 1.474, 1.60311),
    (119.473, 2.509, None),
    (-102.517, 1.354, 1.67),
    (57.623, 16.33, None),  # 15
    (INF, 1.0, None),
    (151.451, 2.5, 1.6968),
    (-125.307, 2.0, None),
    (42.511, 9.0, 1.5817),
    (-52.83, 1.2, 1.80741),  # 20
    (-179.694, 1.144, None),
    (96.194, 2.0, 1.7725),
    (30.278, 4.441, None),
    (44.957, 2.0, 1.6968),
    (40.714, 0.1, None),  # 25
    (40.714, 4.5, 1.71736),
    (49.778, 3.0, None),
    (-47.43, 2.0, 1.7106),
    (-41.828, 7.392, None),
    (INF, 1.434, 1.5168),  # 30
    (INF, 53.576561, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-3")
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
