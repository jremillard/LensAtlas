"""Projection television lens with plastic aspheres, 11.77 mm F/3, embodiment 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (32.79982, 3.502097e-05, -8.659474e-08, 1.254221e-10, -6.621484e-14, -1.05832e-17, 2.183465e-20),
    2: (-3.143952, 3.812891e-05, -1.303601e-07, 2.349004e-10, -1.595244e-13, -2.334303e-18, 3.338646e-20),
    17: (-96.65446, 1.881046e-06, -1.372124e-07, -1.411683e-10, 2.626272e-12, -9.930887e-15, 1.444762e-17),
    18: (-2.165457, 3.451288e-06, -3.241644e-08, -4.953759e-10, 3.387749e-12, -9.61484e-15, 1.106609e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-523.6556, 4.0, 1.491),  # 1
    (514.0728, 0.25, None),
    (37.515, 2.1, 1.804),
    (21.736, 10.77, None),
    (2217.9, 3.14, 1.712995),  # 5
    (35.336, 18.25, None),
    (313.31, 17.0, 1.816),
    (1904.3, 15.56, None),
    (33.114, 3.0, 1.80518),
    (201.15, 8.02, None),  # 10
    (INF, 15.18, None),
    (-22.032, 1.5, 1.846658),
    (22.032, 6.6, 1.804),
    (-62.301, 2.16, None),
    (41.22, 8.0, 1.8042),  # 15
    (-45.149, 0.25, None),
    (83.18422, 3.34, 1.491),
    (-137.8496, 5.03, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.74, 1.471693),
    (INF, 1.549556, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-7")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
