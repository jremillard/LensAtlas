"""Projection television lens, 5 lenses, F/1, f = 89.14 mm. Optiland 0.7.1.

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
DISTANCE = 806.85  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.215, -9.142e-07, 4.255e-10, 4.998e-13, -1.636e-16),
    2: (0.0, -8.493e-07, 2.118e-09, -3.406e-13, 3.142e-17),
    3: (0.0, 7.63e-06, -3.05e-09, 7.101e-13, -8.919e-17),
    4: (0.0, 7.4e-06, -4.444e-09, 1.42e-12, -2.379e-16),
    7: (0.0, -2.305e-06, 2.2e-10, -2.716e-12, 1.381e-15),
    8: (0.0, -1.357e-06, 3.512e-10, -2.32e-12, 1.246e-15),
    9: (-1.0, 3.067e-07, -4.795e-10, 4.787e-13, -1.173e-16),
    12: (0.0, -3.847e-07, 4.486e-12, 5.532e-15, 4.472e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (95.607, 8.451, 1.492),  # 1
    (486.614, 11.12, None),
    (-106.194, 4.093, 1.492),
    (-236.31, 13.621, None),
    (74.447, 28.221, 1.519),  # 5
    (-210.172, 26.534, None),
    (-903.423, 6.76, 1.491),
    (-117.581, 36.0, None),
    (-45.38, 3.2, 1.491),
    (-65.0, 5.0, 1.433),  # 10
    (INF, 13.0, 1.542),
    (-500.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792217A/example-11")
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
