"""Endoscope objective, 7 elements, 0.566 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.029  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.017775, 0.0514143, -0.146876, 0.0966753),
    6: (-10.486544, 0.181585, -0.0961834, 0.0249683, -0.00257298),
    18: (0.0, 0.17781, -0.137418, 0.137236, -0.0190231),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.286885, 1.883),  # 1
    (0.79205, 0.467213, None),
    (INF, 0.468048, 1.9343),
    (-2.84888, 0.081967, None),
    (-21.31148, 0.870556, 1.5163),  # 5
    (1.12433, 0.567778, None),
    (INF, 0.491803, 1.5163),
    (INF, 0.02459, None),
    (INF, 0.087009, None),
    (12.29508, 0.948401, 1.816),  # 10
    (-4.49367, 0.170697, None),
    (2.32825, 1.270492, 1.7292),
    (-2.73661, 0.327869, 1.9343),
    (-28.22847, 0.233287, None),
    (INF, 0.327869, 1.5163),  # 15
    (INF, 0.118685, None),
    (2.87047, 1.147541, 1.5163),
    (-2.86885, 0.532787, None),
    (INF, 0.737705, 1.5163),
    (INF, 0.57377, 1.5163),  # 20
    (INF, 0.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9563040B2/example-2")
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
