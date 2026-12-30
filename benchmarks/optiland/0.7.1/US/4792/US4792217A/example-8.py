"""Projection television lens, 5 lenses, F/1, f = 87.65 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 806.71  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.856, -9.674e-07, 2.689e-10, 4.717e-13, -1.331e-16),
    2: (0.0, -9.379e-07, 1.937e-09, -3.829e-13, 4.519e-17),
    3: (0.0, 7.735e-06, -3.119e-09, 7.03e-13, -9.336e-17),
    4: (0.0, 7.476e-06, -4.46e-09, 1.37e-12, -2.204e-16),
    7: (0.0, -2.16e-06, -1.483e-10, -2.878e-12, 2.036e-15),
    8: (0.0, -1.008e-06, -4.783e-10, -1.924e-12, 1.615e-15),
    9: (-1.0, 2.225e-06, -2.43e-09, 1.268e-12, -2.874e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (87.89, 8.5, 1.492),  # 1
    (563.116, 11.737, None),
    (-109.643, 4.299, 1.492),
    (-293.821, 20.117, None),
    (68.684, 23.009, 1.519),  # 5
    (-252.248, 22.621, None),
    (-1638.876, 5.0, 1.491),
    (-155.408, 39.516, None),
    (-38.505, 3.2, 1.491),
    (-55.0, 5.0, 1.433),  # 10
    (INF, 10.3, 1.542),
    (-368.913, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792217A/example-8")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
