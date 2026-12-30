"""Wide projection lens with a long space behind it, 11.8 mm, F/3, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (32.79982, 3.5020967e-05, -8.659474e-08, 1.2542213e-10, -6.6214841e-14, -1.0583201e-17, 2.1834647e-20),
    2: (-3.143952, 3.8128909e-05, -1.3036009e-07, 2.3490044e-10, -1.595244e-13, -2.3343029e-18, 3.3386459e-20),
    22: (-96.65446, 1.8810461e-06, -1.372124e-07, -1.4116834e-10, 2.6262719e-12, -9.9308871e-15, 1.4447615e-17),
    23: (-2.165457, 3.4512883e-06, -3.2416442e-08, -4.9537585e-10, 3.3877491e-12, -9.6148395e-15, 1.1066089e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-523.6556, 4.0, 1.491),  # 1
    (514.0728, 0.5304008, None),
    (33.83429, 5.479604, 1.816),
    (18.11977, 7.402664, None),
    (60.944, 1.930828, 1.5168),  # 5
    (29.00685, 5.523577, None),
    (-62.45322, 15.25701, 1.915357),
    (-694.9453, 30.34551, None),
    (26.82546, 3.041943, 1.846659),
    (-365.2097, 1.68066, 1.8061),  # 10
    (257.9009, 0.2485364, None),
    (INF, 10.12673, None),
    (-42.11169, 6.136205, 1.668921),
    (-23.92971, 1.092819, None),
    (-18.54591, 1.508804, 1.84666),  # 15
    (18.54591, 4.072995, 1.79712),
    (234.3953, 2.943065, None),
    (35.36946, 6.982814, 1.43425),
    (-37.2984, 0.8544881, None),
    (37.99807, 6.120832, 1.5168),  # 20
    (-123.2559, 0.4768649, None),
    (83.18422, 3.34, 1.491),
    (-137.8496, 5.03, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 25
    (INF, 2.74, 1.471693),
    (INF, 1.547538, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452728B2/embodiment-1")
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
