"""Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 15. Optiland 0.7.1.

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
DISTANCE = 658.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (47.73011, 3.745201e-05, -9.428939e-08, 1.603991e-10, -9.534442e-14, -1.690193e-17, 6.275441e-20),
    2: (46.64074, 3.551608e-05, -1.21375e-07, 2.432507e-10, -1.82963e-13, -4.737799e-19, 3.942747e-20),
    17: (-86.71127, 1.665085e-05, -2.138813e-07, -5.521734e-10, 3.391058e-12, -7.559908e-15, 1.603144e-17),
    18: (-100.0012, 1.78566e-05, -1.324628e-07, -8.530855e-10, 4.248764e-12, -7.870512e-15, 1.240947e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15247.92, 2.694712, 1.489992),  # 1
    (5848.48, 0.2497689, None),
    (34.74974, 1.504101, 1.834807),
    (18.92363, 9.93905, None),
    (-801.5277, 3.479532, 1.651597),  # 5
    (31.99432, 9.869403, None),
    (282.4274, 13.00055, 1.816),
    (-1313.844, 22.70748, None),
    (29.96767, 1.500667, 1.808095),
    (347.0915, 0.7294937, None),  # 10
    (INF, 16.36707, None),
    (-26.88375, 1.739384, 1.92286),
    (22.01737, 6.057039, 1.799516),
    (-50.75866, 4.457914, None),
    (40.41164, 5.506336, 1.788),  # 15
    (-50.29862, 0.2504059, None),
    (82.25537, 1.496328, 1.489992),
    (-3550.295, 5.0, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.74, 1.471693),
    (INF, 1.579896, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-15")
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
