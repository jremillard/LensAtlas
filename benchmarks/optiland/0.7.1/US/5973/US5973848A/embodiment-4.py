"""Projection lens, 9 elements, 20.09 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (19.072972, 5.95539e-06, -4.35982e-09, 2.57916e-12, -3.53528e-16),
    2: (3.594281, 5.99511e-06, -7.21013e-09, 6.28832e-12, -1.95026e-15),
    17: (-27.952219, 4.44726e-06, -1.67489e-08, -3.47749e-12, 1.14415e-14),
    18: (30.0, 5.67467e-06, -7.95368e-09, -7.81468e-12, 1.44074e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (169.48326, 7.0, 1.49091),  # 1
    (143.16057, 0.3, None),
    (81.47967, 2.0, 1.6968),
    (33.42615, 5.88, None),
    (59.97288, 2.0, 1.61293),  # 5
    (47.80968, 2.55, None),
    (76.91826, 2.0, 1.63854),
    (35.11541, 55.0, None),
    (41.53543, 3.5, 1.69894),
    (-604.13521, 1.99, None),  # 10
    (INF, 25.79, None),
    (-30.31429, 2.79, 1.78472),
    (31.43325, 12.65, 1.6968),
    (-60.88761, 0.5, None),
    (48.60276, 15.0, 1.6485),  # 15
    (-69.43146, 0.3, None),
    (82.49091, 2.82, 1.49091),
    (444.10635, 6.0, None),
    (INF, 38.0, 1.5168),
    (INF, 9.141157, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973848A/embodiment-4")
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
