"""Projection television lens, 5 lenses, F/1, f = 86.5 mm. Optiland 0.7.1.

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
DISTANCE = 806.49  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -1.426e-06, 2.968e-10, 3.034e-13, -9.823e-17),
    2: (0.0, -9.874e-07, 1.666e-09, -4.104e-13, 4.386e-17),
    3: (0.0, 7.703e-06, -3.199e-09, 7.223e-13, -6.171e-17),
    4: (0.0, 6.818e-06, -4.374e-09, 1.381e-12, -1.907e-16),
    7: (0.0, -2.303e-06, -2.919e-09, 2.047e-12, -2.029e-16),
    8: (0.0, -1.246e-06, -2.782e-09, 2.158e-12, -2.226e-16),
    9: (-1.0, -4.679e-08, -2.191e-09, 1.305e-12, -4.31e-16),
    10: (-0.9, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (104.28, 8.08, 1.492),  # 1
    (-952.5, 11.258, None),
    (-64.718, 5.0, 1.492),
    (-95.381, 22.033, None),
    (67.375, 32.992, 1.519),  # 5
    (-162.768, 17.436, None),
    (7213.703, 4.001, 1.491),
    (-3011.732, 34.0, None),
    (-34.408, 3.2, 1.491),
    (-36.0, 5.0, 1.433),  # 10
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792217A/example-7")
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
