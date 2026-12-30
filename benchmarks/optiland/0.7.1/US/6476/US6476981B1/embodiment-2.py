"""Projection television lens with plastic aspheres, 11.8 mm F/3, embodiment 2. Optiland 0.7.1.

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
    1: (99.7967, 3.55812e-05, -8.508987e-08, 1.276517e-10, -6.963811e-14, -1.0259e-17, 2.658208e-20),
    2: (-37.5129, 3.79901e-05, -1.277095e-07, 2.387996e-10, -1.694814e-13, -1.924539e-18, 3.56469e-20),
    17: (-63.68665, 6.633412e-06, -1.87145e-07, -3.75579e-10, 2.803074e-12, -8.24862e-15, 1.305476e-17),
    18: (1.586652, 8.736506e-06, -8.916185e-08, -6.724678e-10, 3.50418e-12, -7.944529e-15, 8.905515e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1710.84, 4.0, 1.491),  # 1
    (411.2035, 0.2498413, None),
    (36.60318, 2.1, 1.834807),
    (19.94054, 11.04508, None),
    (-604.3048, 7.417911, 1.651597),  # 5
    (37.91543, 11.40665, None),
    (327.2071, 16.99859, 1.834807),
    (6237.36, 15.47037, None),
    (30.04677, 3.0, 1.846659),
    (109.3535, 4.394806, None),  # 10
    (INF, 16.47393, None),
    (-22.77507, 1.498516, 1.84666),
    (23.12486, 5.2, 1.816),
    (-57.34652, 2.15917, None),
    (37.80682, 8.0, 1.788),  # 15
    (-53.31699, 0.2514563, None),
    (69.65503, 2.5, 1.491),
    (-130.9394, 5.0, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.74, 1.471693),
    (INF, 1.566919, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-2")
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
