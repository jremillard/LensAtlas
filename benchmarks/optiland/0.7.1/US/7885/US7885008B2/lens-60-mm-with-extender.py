"""Cinema projection lens, 75 mm, with focal length extender. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 8.9e-08, -1.7e-10, -7e-14),
    13: (0.0, 6.1e-08, -2e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (260.116, 6.0, 1.6477),  # 1
    (83.104, 13.18, None),
    (279.392, 6.0, 1.497),
    (59.207, 26.8, None),
    (-41.633, 10.0, 1.5168),  # 5
    (-45.62, 0.1, None),
    (206.589, 9.3, 1.5584),
    (-120.219, 3.5, None),
    (44.003, 9.45, 1.5688),
    (47.538, 33.32, None),  # 10
    (49.083, 5.71, 1.497),
    (30.177, 7.12, None),
    (-447.776, 1.9, 1.62),
    (62.709, 1.08, None),
    (50.447, 9.9, 1.603),  # 15
    (-135.991, 10.61, None),
    (62.451, 4.97, 1.8467),
    (108.556, 3.24, 1.883),
    (86.779, 5.63, None),
    (-163.039, 2.41, 1.883),  # 20
    (180.333, 23.02, None),
    (-450.881, 15.57, 1.5924),
    (-35.655, 21.6, 1.6134),
    (-62.146, 11.39, None),
    (-995.653, 4.94, 1.6134),  # 25
    (56.656, 5.0, None),
    (65.581, 11.7, 1.4388),
    (-165.829, 0.12, None),
    (84.755, 7.7, 1.4388),
    (-750.449, 12.0, None),  # 30
    (INF, 116.5, 1.5168),
    (INF, 3.0, 1.5085),
    (INF, 4.0866, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885008B2/lens-60-mm-with-extender")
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
